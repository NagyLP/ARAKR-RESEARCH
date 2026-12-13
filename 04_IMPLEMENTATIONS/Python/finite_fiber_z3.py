"""Z3-backed solver adapter for explicitly finite integer-state models.

ID: ARAKR-FINITE-FIBER-Z3-R1

The adapter deliberately targets small, explicitly finite integer domains.
The exhaustive implementation in finite_fiber.py remains the independent
reference oracle. Z3 results are checked against the model's Python forward
function before witnesses are returned.

This module is NOT a SHA-256 bit-vector encoding. CL-007 word-level formulas
belong in a later, separately reviewed module.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from itertools import product
from typing import Callable, Sequence

import z3

from finite_fiber import FiniteFiberIndex


State = tuple[int, ...]
Output = tuple[int, ...]
PythonForward = Callable[[State], Sequence[int]]
SymbolicForward = Callable[[tuple[z3.ArithRef, ...]], Sequence[z3.ArithRef]]
PythonProperty = Callable[[State], int]
SymbolicProperty = Callable[[tuple[z3.ArithRef, ...]], z3.ArithRef]


class SolverModelContractError(RuntimeError):
    """Raised when Python and symbolic model definitions disagree."""


@dataclass(frozen=True)
class FiniteIntModel:
    """A finite Cartesian product of integer domains and exact forward maps."""

    model_id: str
    variable_domains: tuple[tuple[int, ...], ...]
    output_arity: int
    forward_python: PythonForward
    forward_symbolic: SymbolicForward

    def __post_init__(self) -> None:
        if not self.model_id:
            raise ValueError("model_id must be non-empty")
        if not self.variable_domains:
            raise ValueError("at least one state variable is required")
        if self.output_arity <= 0:
            raise ValueError("output_arity must be positive")

        normalized: list[tuple[int, ...]] = []
        for index, raw_domain in enumerate(self.variable_domains):
            values = tuple(raw_domain)
            if not values:
                raise ValueError("variable domain %d is empty" % index)
            if any(type(value) is not int for value in values):
                raise TypeError("variable domain %d must contain integers" % index)
            if len(set(values)) != len(values):
                raise ValueError("variable domain %d contains duplicates" % index)
            normalized.append(values)

        object.__setattr__(self, "variable_domains", tuple(normalized))

    @property
    def domain_size(self) -> int:
        size = 1
        for values in self.variable_domains:
            size *= len(values)
        return size

    def python_output(self, state: State) -> Output:
        state = self.validate_state(state)
        output = tuple(self.forward_python(state))
        if len(output) != self.output_arity:
            raise SolverModelContractError(
                "%s Python forward map returned %d outputs; expected %d"
                % (self.model_id, len(output), self.output_arity)
            )
        if any(type(value) is not int for value in output):
            raise SolverModelContractError(
                "%s Python outputs must be integers" % self.model_id
            )
        return output

    def validate_state(self, state: Sequence[int]) -> State:
        values = tuple(state)
        if len(values) != len(self.variable_domains):
            raise ValueError(
                "state must contain exactly %d variables"
                % len(self.variable_domains)
            )
        for index, (value, allowed) in enumerate(
            zip(values, self.variable_domains)
        ):
            if type(value) is not int:
                raise TypeError("state variable %d must be an integer" % index)
            if value not in allowed:
                raise ValueError(
                    "state variable %d=%d is outside its declared domain"
                    % (index, value)
                )
        return values

    def validate_observation(self, observation: Sequence[int]) -> Output:
        values = tuple(observation)
        if len(values) != self.output_arity:
            raise ValueError(
                "observation must contain exactly %d outputs" % self.output_arity
            )
        if any(type(value) is not int for value in values):
            raise TypeError("observation values must be integers")
        return values

    def symbolic_output(
        self, variables: tuple[z3.ArithRef, ...]
    ) -> tuple[z3.ArithRef, ...]:
        output = tuple(self.forward_symbolic(variables))
        if len(output) != self.output_arity:
            raise SolverModelContractError(
                "%s symbolic forward map returned %d outputs; expected %d"
                % (self.model_id, len(output), self.output_arity)
            )
        for expression in output:
            if expression.sort() != z3.IntSort():
                raise SolverModelContractError(
                    "%s symbolic outputs must use Z3 integer arithmetic"
                    % self.model_id
                )
        return output


@dataclass(frozen=True)
class SolverFiberResult:
    model_id: str
    observation: Output
    status: str  # SAT | UNSAT | UNKNOWN
    complete: bool
    preimages: tuple[State, ...]
    check_count: int
    reason_unknown: str | None
    formula_smt2: str
    formula_sha256: str
    solver_version: str


@dataclass(frozen=True)
class FiberOracleComparison:
    status: str  # MATCH | MISMATCH | UNKNOWN
    observation: Output
    solver_result: SolverFiberResult
    reference_preimages: tuple[State, ...]
    detail: str


@dataclass(frozen=True)
class PropertySolverResult:
    status: str  # UNIQUE | AMBIGUOUS | INCONSISTENT | UNKNOWN
    feasibility: str  # SAT | UNSAT | UNKNOWN
    witness_pair: tuple[State, State] | None
    reason_unknown: str | None
    feasibility_formula_sha256: str
    ambiguity_formula_smt2: str
    ambiguity_formula_sha256: str
    solver_version: str


@dataclass(frozen=True)
class InjectivitySolverResult:
    status: str  # INJECTIVE | NONINJECTIVE | UNKNOWN
    witness_pair: tuple[State, State] | None
    collision_output: Output | None
    reason_unknown: str | None
    formula_smt2: str
    formula_sha256: str
    solver_version: str


def _formula_digest(formula_smt2: str) -> str:
    return hashlib.sha256(formula_smt2.encode("utf-8")).hexdigest()


def _new_solver(timeout_ms: int | None) -> z3.Solver:
    if timeout_ms is not None:
        if type(timeout_ms) is not int or timeout_ms <= 0:
            raise ValueError("timeout_ms must be a positive integer")
    solver = z3.Solver()
    if timeout_ms is not None:
        solver.set(timeout=timeout_ms)
    return solver


def _new_variables(
    model: FiniteIntModel, prefix: str
) -> tuple[z3.ArithRef, ...]:
    return tuple(
        z3.Int("%s_%d" % (prefix, index))
        for index in range(len(model.variable_domains))
    )


def _add_domain_constraints(
    solver: z3.Solver,
    model: FiniteIntModel,
    variables: tuple[z3.ArithRef, ...],
) -> None:
    for variable, allowed in zip(variables, model.variable_domains):
        solver.add(z3.Or(*[variable == value for value in allowed]))


def _add_observation_constraints(
    solver: z3.Solver,
    symbolic_output: tuple[z3.ArithRef, ...],
    observation: Output,
) -> None:
    solver.add(
        *[
            expression == expected
            for expression, expected in zip(symbolic_output, observation)
        ]
    )


def _eval_int(model: z3.ModelRef, expression: z3.ArithRef) -> int:
    value = model.eval(expression, model_completion=True)
    if not z3.is_int_value(value):
        raise SolverModelContractError(
            "Z3 returned a non-integer value for an integer expression: %s"
            % value
        )
    return value.as_long()


def _extract_state(
    z3_model: z3.ModelRef, variables: tuple[z3.ArithRef, ...]
) -> State:
    return tuple(_eval_int(z3_model, variable) for variable in variables)


def _validate_solver_witness(
    model: FiniteIntModel,
    z3_model: z3.ModelRef,
    variables: tuple[z3.ArithRef, ...],
    symbolic_output: tuple[z3.ArithRef, ...],
) -> tuple[State, Output]:
    state = model.validate_state(_extract_state(z3_model, variables))
    symbolic_values = tuple(
        _eval_int(z3_model, expression) for expression in symbolic_output
    )
    python_values = model.python_output(state)
    if symbolic_values != python_values:
        raise SolverModelContractError(
            "%s Python/Z3 forward mismatch for state %r: Python=%r, Z3=%r"
            % (model.model_id, state, python_values, symbolic_values)
        )
    return state, python_values


def enumerate_solver_fiber(
    model: FiniteIntModel,
    observation: Sequence[int],
    timeout_ms: int | None = None,
) -> SolverFiberResult:
    """Enumerate all Z3 models for F(x)=observation by blocking each state.

    SAT/UNSAT is reported only after model enumeration terminates with UNSAT.
    If Z3 returns UNKNOWN at any point, all candidates found so far are retained
    but the result status is UNKNOWN and complete=False.
    """
    target = model.validate_observation(observation)
    solver = _new_solver(timeout_ms)
    variables = _new_variables(model, "fiber_x")
    symbolic_output = model.symbolic_output(variables)
    _add_domain_constraints(solver, model, variables)
    _add_observation_constraints(solver, symbolic_output, target)

    base_formula = solver.to_smt2()
    preimages: list[State] = []
    check_count = 0

    while True:
        check = solver.check()
        check_count += 1
        if check == z3.sat:
            z3_model = solver.model()
            state, output = _validate_solver_witness(
                model, z3_model, variables, symbolic_output
            )
            if output != target:
                raise SolverModelContractError(
                    "Z3 witness does not satisfy requested observation"
                )
            if state in preimages:
                raise SolverModelContractError(
                    "Z3 returned a duplicate state despite blocking clauses"
                )
            preimages.append(state)
            solver.add(
                z3.Or(
                    *[
                        variable != value
                        for variable, value in zip(variables, state)
                    ]
                )
            )
            continue

        if check == z3.unsat:
            ordered = tuple(sorted(preimages))
            return SolverFiberResult(
                model_id=model.model_id,
                observation=target,
                status="SAT" if ordered else "UNSAT",
                complete=True,
                preimages=ordered,
                check_count=check_count,
                reason_unknown=None,
                formula_smt2=base_formula,
                formula_sha256=_formula_digest(base_formula),
                solver_version=z3.get_version_string(),
            )

        partial = tuple(sorted(preimages))
        return SolverFiberResult(
            model_id=model.model_id,
            observation=target,
            status="UNKNOWN",
            complete=False,
            preimages=partial,
            check_count=check_count,
            reason_unknown=solver.reason_unknown(),
            formula_smt2=base_formula,
            formula_sha256=_formula_digest(base_formula),
            solver_version=z3.get_version_string(),
        )


def compare_fiber_to_exhaustive(
    model: FiniteIntModel,
    observation: Sequence[int],
    reference: FiniteFiberIndex[State, Output],
    timeout_ms: int | None = None,
) -> FiberOracleComparison:
    """Compare the complete Z3 fiber with the independent exhaustive oracle."""
    target = model.validate_observation(observation)
    declared_domain = set(product(*model.variable_domains))
    reference_domain = set(reference.domain)
    if declared_domain != reference_domain:
        raise ValueError(
            "reference domain must equal the model's full Cartesian product"
        )

    expected = tuple(sorted(reference.preimages(target)))
    solver_result = enumerate_solver_fiber(model, target, timeout_ms)

    if not solver_result.complete:
        return FiberOracleComparison(
            status="UNKNOWN",
            observation=target,
            solver_result=solver_result,
            reference_preimages=expected,
            detail=solver_result.reason_unknown or "solver did not complete",
        )

    if solver_result.preimages != expected:
        return FiberOracleComparison(
            status="MISMATCH",
            observation=target,
            solver_result=solver_result,
            reference_preimages=expected,
            detail="complete Z3 preimage set differs from exhaustive reference",
        )

    expected_status = "SAT" if expected else "UNSAT"
    if solver_result.status != expected_status:
        return FiberOracleComparison(
            status="MISMATCH",
            observation=target,
            solver_result=solver_result,
            reference_preimages=expected,
            detail="Z3 feasibility status differs from exhaustive reference",
        )

    return FiberOracleComparison(
        status="MATCH",
        observation=target,
        solver_result=solver_result,
        reference_preimages=expected,
        detail="complete preimage sets and feasibility classifications agree",
    )


def classify_property_with_solver(
    model: FiniteIntModel,
    observation: Sequence[int],
    property_python: PythonProperty,
    property_symbolic: SymbolicProperty,
    timeout_ms: int | None = None,
) -> PropertySolverResult:
    """Classify a scalar integer property using a two-state ambiguity query.

    First, a single-state feasibility check establishes that the fiber is
    non-empty. Then Z3 asks whether two states in that fiber can disagree on
    the requested property. SAT gives an ambiguity witness; UNSAT plus the
    separate feasibility SAT check gives UNIQUE; UNKNOWN remains UNKNOWN.
    """
    target = model.validate_observation(observation)

    feasibility_solver = _new_solver(timeout_ms)
    feasibility_variables = _new_variables(model, "property_feasible_x")
    feasibility_output = model.symbolic_output(feasibility_variables)
    _add_domain_constraints(feasibility_solver, model, feasibility_variables)
    _add_observation_constraints(feasibility_solver, feasibility_output, target)
    feasibility_formula = feasibility_solver.to_smt2()
    feasibility_check = feasibility_solver.check()

    if feasibility_check == z3.unsat:
        return PropertySolverResult(
            status="INCONSISTENT",
            feasibility="UNSAT",
            witness_pair=None,
            reason_unknown=None,
            feasibility_formula_sha256=_formula_digest(feasibility_formula),
            ambiguity_formula_smt2="",
            ambiguity_formula_sha256=_formula_digest(""),
            solver_version=z3.get_version_string(),
        )

    if feasibility_check == z3.unknown:
        return PropertySolverResult(
            status="UNKNOWN",
            feasibility="UNKNOWN",
            witness_pair=None,
            reason_unknown=feasibility_solver.reason_unknown(),
            feasibility_formula_sha256=_formula_digest(feasibility_formula),
            ambiguity_formula_smt2="",
            ambiguity_formula_sha256=_formula_digest(""),
            solver_version=z3.get_version_string(),
        )

    feasibility_model = feasibility_solver.model()
    _validate_solver_witness(
        model, feasibility_model, feasibility_variables, feasibility_output
    )

    ambiguity_solver = _new_solver(timeout_ms)
    left_variables = _new_variables(model, "property_left_x")
    right_variables = _new_variables(model, "property_right_x")
    left_output = model.symbolic_output(left_variables)
    right_output = model.symbolic_output(right_variables)
    _add_domain_constraints(ambiguity_solver, model, left_variables)
    _add_domain_constraints(ambiguity_solver, model, right_variables)
    _add_observation_constraints(ambiguity_solver, left_output, target)
    _add_observation_constraints(ambiguity_solver, right_output, target)

    left_property = property_symbolic(left_variables)
    right_property = property_symbolic(right_variables)
    if (
        left_property.sort() != z3.IntSort()
        or right_property.sort() != z3.IntSort()
    ):
        raise SolverModelContractError("symbolic properties must be Z3 integers")
    ambiguity_solver.add(left_property != right_property)
    ambiguity_formula = ambiguity_solver.to_smt2()
    ambiguity_check = ambiguity_solver.check()

    if ambiguity_check == z3.unsat:
        return PropertySolverResult(
            status="UNIQUE",
            feasibility="SAT",
            witness_pair=None,
            reason_unknown=None,
            feasibility_formula_sha256=_formula_digest(feasibility_formula),
            ambiguity_formula_smt2=ambiguity_formula,
            ambiguity_formula_sha256=_formula_digest(ambiguity_formula),
            solver_version=z3.get_version_string(),
        )

    if ambiguity_check == z3.unknown:
        return PropertySolverResult(
            status="UNKNOWN",
            feasibility="SAT",
            witness_pair=None,
            reason_unknown=ambiguity_solver.reason_unknown(),
            feasibility_formula_sha256=_formula_digest(feasibility_formula),
            ambiguity_formula_smt2=ambiguity_formula,
            ambiguity_formula_sha256=_formula_digest(ambiguity_formula),
            solver_version=z3.get_version_string(),
        )

    ambiguity_model = ambiguity_solver.model()
    left_state, left_values = _validate_solver_witness(
        model, ambiguity_model, left_variables, left_output
    )
    right_state, right_values = _validate_solver_witness(
        model, ambiguity_model, right_variables, right_output
    )
    left_value = property_python(left_state)
    right_value = property_python(right_state)
    symbolic_left_value = _eval_int(ambiguity_model, left_property)
    symbolic_right_value = _eval_int(ambiguity_model, right_property)

    if left_values != target or right_values != target:
        raise SolverModelContractError(
            "ambiguity witness does not satisfy the requested observation"
        )
    if type(left_value) is not int or type(right_value) is not int:
        raise SolverModelContractError("Python properties must return integers")
    if (left_value, right_value) != (
        symbolic_left_value,
        symbolic_right_value,
    ):
        raise SolverModelContractError(
            "Python/Z3 property mismatch for ambiguity witness"
        )
    if left_value == right_value:
        raise SolverModelContractError(
            "Z3 ambiguity witness does not disagree on the Python property"
        )

    return PropertySolverResult(
        status="AMBIGUOUS",
        feasibility="SAT",
        witness_pair=(left_state, right_state),
        reason_unknown=None,
        feasibility_formula_sha256=_formula_digest(feasibility_formula),
        ambiguity_formula_smt2=ambiguity_formula,
        ambiguity_formula_sha256=_formula_digest(ambiguity_formula),
        solver_version=z3.get_version_string(),
    )


def check_global_injectivity(
    model: FiniteIntModel,
    timeout_ms: int | None = None,
) -> InjectivitySolverResult:
    """Check injectivity over the model's complete declared finite domain."""
    solver = _new_solver(timeout_ms)
    left_variables = _new_variables(model, "injectivity_left_x")
    right_variables = _new_variables(model, "injectivity_right_x")
    left_output = model.symbolic_output(left_variables)
    right_output = model.symbolic_output(right_variables)

    _add_domain_constraints(solver, model, left_variables)
    _add_domain_constraints(solver, model, right_variables)
    solver.add(
        *[
            left == right
            for left, right in zip(left_output, right_output)
        ]
    )
    solver.add(
        z3.Or(
            *[
                left != right
                for left, right in zip(left_variables, right_variables)
            ]
        )
    )
    formula = solver.to_smt2()
    check = solver.check()

    if check == z3.unsat:
        return InjectivitySolverResult(
            status="INJECTIVE",
            witness_pair=None,
            collision_output=None,
            reason_unknown=None,
            formula_smt2=formula,
            formula_sha256=_formula_digest(formula),
            solver_version=z3.get_version_string(),
        )

    if check == z3.unknown:
        return InjectivitySolverResult(
            status="UNKNOWN",
            witness_pair=None,
            collision_output=None,
            reason_unknown=solver.reason_unknown(),
            formula_smt2=formula,
            formula_sha256=_formula_digest(formula),
            solver_version=z3.get_version_string(),
        )

    z3_model = solver.model()
    left_state, left_values = _validate_solver_witness(
        model, z3_model, left_variables, left_output
    )
    right_state, right_values = _validate_solver_witness(
        model, z3_model, right_variables, right_output
    )
    if left_state == right_state or left_values != right_values:
        raise SolverModelContractError(
            "Z3 returned an invalid non-injectivity witness"
        )

    return InjectivitySolverResult(
        status="NONINJECTIVE",
        witness_pair=(left_state, right_state),
        collision_output=left_values,
        reason_unknown=None,
        formula_smt2=formula,
        formula_sha256=_formula_digest(formula),
        solver_version=z3.get_version_string(),
    )
