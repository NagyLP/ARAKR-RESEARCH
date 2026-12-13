"""Exact modular-differential analysis and T3-constrained CL-007 search.

For C_r(H) = H + P_r(H) modulo 2**32, two states H and H+Delta
collide exactly when

    P_r(H + Delta) - P_r(H) = -Delta  (mod 2**32).

The T3 additive subgroup parameterizes every collision difference for r=1,2,3
under the structural theorem recorded in the repository. This module encodes
that necessary-difference restriction as an exact 32-bit Z3 formula. It does
not assume that every subgroup element is realizable by a collision.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from typing import Sequence

import z3

from cl007_bidirectional import forward_working_bv
from cl007_multirc_probe import K, MASK, compress_r, forward_r


class DifferentialModelContractError(RuntimeError):
    """Raised when an exact differential identity or SAT witness fails."""


def _word(value: int, name: str) -> int:
    if type(value) is not int:
        raise TypeError("%s must be an integer" % name)
    return value & MASK


def _normalize_words(
    words: Sequence[int], expected_length: int, name: str
) -> tuple[int, ...]:
    values = tuple(words)
    if len(values) != expected_length:
        raise ValueError("%s must contain exactly %d words" % (name, expected_length))
    return tuple(_word(value, "%s[%d]" % (name, i)) for i, value in enumerate(values))


def _normalize_schedule(schedule: Sequence[int], rounds: int) -> tuple[int, ...]:
    if type(rounds) is not int or not 1 <= rounds <= 64:
        raise ValueError("rounds must be an integer in [1, 64]")
    values = tuple(_word(value, "schedule[%d]" % i) for i, value in enumerate(schedule))
    if len(values) < rounds:
        raise ValueError("schedule must contain at least %d words" % rounds)
    return values


def modular_difference(left: Sequence[int], right: Sequence[int]) -> tuple[int, ...]:
    """Return right-left coordinate-wise in Z/(2**32 Z)."""
    lhs = tuple(left)
    rhs = tuple(right)
    if len(lhs) != len(rhs):
        raise ValueError("left and right must have equal lengths")
    return tuple((_word(rhs[i], "right[%d]" % i) - _word(lhs[i], "left[%d]" % i)) & MASK
                 for i in range(len(lhs)))


def xor_difference(left: Sequence[int], right: Sequence[int]) -> tuple[int, ...]:
    """Return coordinate-wise XOR difference; not interchangeable with modular_difference."""
    lhs = tuple(left)
    rhs = tuple(right)
    if len(lhs) != len(rhs):
        raise ValueError("left and right must have equal lengths")
    return tuple(_word(lhs[i], "left[%d]" % i) ^ _word(rhs[i], "right[%d]" % i)
                 for i in range(len(lhs)))


def boolean_derivative(
    state: Sequence[int],
    word_index: int,
    bit_index: int,
    schedule: Sequence[int],
    rounds: int,
    *,
    include_feedforward: bool = True,
) -> tuple[int, ...]:
    """Return the vector Boolean derivative for one input-state bit.

    D_(word_index,bit_index)F(H) = F(H) XOR F(H XOR e_(word_index,bit_index)).

    With include_feedforward=True, F is C_r. Otherwise F is the working-state
    permutation P_r. This is a one-bit XOR perturbation, not the modular T3
    difference convention.
    """
    source = _normalize_words(state, 8, "state")
    if type(word_index) is not int or not 0 <= word_index < 8:
        raise ValueError("word_index must be an integer in [0, 7]")
    if type(bit_index) is not int or not 0 <= bit_index < 32:
        raise ValueError("bit_index must be an integer in [0, 31]")
    if type(include_feedforward) is not bool:
        raise TypeError("include_feedforward must be a bool")
    W = _normalize_schedule(schedule, rounds)
    perturbed = list(source)
    perturbed[word_index] ^= 1 << bit_index

    if include_feedforward:
        original_output = compress_r(source, W, rounds)
        perturbed_output = compress_r(perturbed, W, rounds)
    else:
        original_output = forward_r(source, W, rounds)
        perturbed_output = forward_r(perturbed, W, rounds)

    return xor_difference(original_output, perturbed_output)


def apply_modular_delta(
    state: Sequence[int], delta: Sequence[int]
) -> tuple[int, ...]:
    """Return state+delta coordinate-wise modulo 2**32."""
    source = _normalize_words(state, 8, "state")
    difference = _normalize_words(delta, 8, "delta")
    return tuple((source[i] + difference[i]) & MASK for i in range(8))


def t3_delta_from_parameters(
    rounds: int, parameters: Sequence[int]
) -> tuple[int, ...]:
    """Construct the T3 additive-subgroup difference for r=1,2,3.

    r=1: (d,-d,d,-d,e,-e,e,-e)
    r=2: (a,b,-a,-b,e,f,-e,-f)
    r=3: (a,b,c,-a,e,f,g,-e)
    """
    if rounds not in (1, 2, 3):
        raise ValueError("T3 parameterization is declared only for rounds 1, 2, 3")
    expected = 2 * rounds
    p = _normalize_words(parameters, expected, "parameters")
    neg = lambda value: (-value) & MASK
    if rounds == 1:
        d, e = p
        return (d, neg(d), d, neg(d), e, neg(e), e, neg(e))
    if rounds == 2:
        a, b, e, f = p
        return (a, b, neg(a), neg(b), e, f, neg(e), neg(f))
    a, b, c, e, f, g = p
    return (a, b, c, neg(a), e, f, g, neg(e))


def t3_parameters_from_delta(
    rounds: int, delta: Sequence[int]
) -> tuple[int, ...]:
    """Extract T3 free words and reject differences outside the declared subgroup."""
    d = _normalize_words(delta, 8, "delta")
    if rounds == 1:
        p = (d[0], d[4])
    elif rounds == 2:
        p = (d[0], d[1], d[4], d[5])
    elif rounds == 3:
        p = (d[0], d[1], d[2], d[4], d[5], d[6])
    else:
        raise ValueError("T3 parameterization is declared only for rounds 1, 2, 3")
    if t3_delta_from_parameters(rounds, p) != d:
        raise ValueError("delta does not belong to the declared T3 subgroup")
    return p


@dataclass(frozen=True)
class DifferentialPairEvaluation:
    rounds: int
    left_state: tuple[int, ...]
    delta: tuple[int, ...]
    right_state: tuple[int, ...]
    left_working_state: tuple[int, ...]
    right_working_state: tuple[int, ...]
    working_modular_difference: tuple[int, ...]
    required_working_difference: tuple[int, ...]
    collision_residual: tuple[int, ...]
    left_compression: tuple[int, ...]
    right_compression: tuple[int, ...]
    compression_modular_difference: tuple[int, ...]
    compression_xor_difference: tuple[int, ...]
    is_collision: bool


def evaluate_differential_pair(
    state: Sequence[int],
    delta: Sequence[int],
    schedule: Sequence[int],
    rounds: int,
) -> DifferentialPairEvaluation:
    """Evaluate the exact additive differential identity for a pair of states."""
    left = _normalize_words(state, 8, "state")
    difference = _normalize_words(delta, 8, "delta")
    W = _normalize_schedule(schedule, rounds)
    right = apply_modular_delta(left, difference)

    left_working = forward_r(left, W, rounds)
    right_working = forward_r(right, W, rounds)
    working_diff = modular_difference(left_working, right_working)
    required = tuple((-value) & MASK for value in difference)
    residual = tuple((working_diff[i] - required[i]) & MASK for i in range(8))

    left_compression = compress_r(left, W, rounds)
    right_compression = compress_r(right, W, rounds)
    compression_diff = modular_difference(left_compression, right_compression)
    compression_xor = xor_difference(left_compression, right_compression)
    is_collision = left_compression == right_compression

    if residual != compression_diff:
        raise DifferentialModelContractError(
            "P(H+Delta)-P(H)+Delta does not equal C(H+Delta)-C(H)"
        )
    if is_collision != (residual == (0,) * 8):
        raise DifferentialModelContractError(
            "zero differential residual and compression equality disagree"
        )

    return DifferentialPairEvaluation(
        rounds=rounds,
        left_state=left,
        delta=difference,
        right_state=right,
        left_working_state=left_working,
        right_working_state=right_working,
        working_modular_difference=working_diff,
        required_working_difference=required,
        collision_residual=residual,
        left_compression=left_compression,
        right_compression=right_compression,
        compression_modular_difference=compression_diff,
        compression_xor_difference=compression_xor,
        is_collision=is_collision,
    )


@dataclass(frozen=True)
class T3DifferentialCollisionQuery:
    rounds: int
    schedule: tuple[int, ...]
    state: tuple[z3.BitVecRef, ...]
    parameters: tuple[z3.BitVecRef, ...]
    delta: tuple[z3.BitVecRef, ...]
    solver: z3.Solver
    solver_version: str


@dataclass(frozen=True)
class T3DifferentialCollisionResult:
    status: str
    rounds: int
    schedule: tuple[int, ...]
    left_state: tuple[int, ...] | None
    right_state: tuple[int, ...] | None
    parameters: tuple[int, ...] | None
    delta: tuple[int, ...] | None
    common_output: tuple[int, ...] | None
    reason_unknown: str | None
    formula_smt2: str
    formula_sha256: str
    solver_version: str


def _bv(value: int) -> z3.BitVecNumRef:
    return z3.BitVecVal(value & MASK, 32)


def _new_solver(timeout_ms: int | None) -> z3.Solver:
    if timeout_ms is not None:
        if type(timeout_ms) is not int or timeout_ms <= 0:
            raise ValueError("timeout_ms must be a positive integer")
    solver = z3.Solver()
    if timeout_ms is not None:
        solver.set(timeout=timeout_ms)
    return solver


def _formula_digest(formula: str) -> str:
    return hashlib.sha256(formula.encode("utf-8")).hexdigest()


def build_t3_differential_collision_query(
    schedule: Sequence[int],
    rounds: int,
    timeout_ms: int | None = None,
) -> T3DifferentialCollisionQuery:
    """Build a global two-state collision query restricted by the T3 difference set.

    For r=1,2,3 the encoded difference variables cover the entire additive
    subgroup required by T3. The symbolic equation is the exact modular
    differential condition P_r(H+Delta)-P_r(H)=-Delta.
    """
    if rounds not in (1, 2, 3):
        raise ValueError("T3 differential search supports rounds 1, 2, 3 only")
    W = _normalize_schedule(schedule, rounds)
    solver = _new_solver(timeout_ms)
    state = tuple(
        z3.BitVec("cl007_t3_r%d_state_%d" % (rounds, i), 32)
        for i in range(8)
    )
    parameters = tuple(
        z3.BitVec("cl007_t3_r%d_parameter_%d" % (rounds, i), 32)
        for i in range(2 * rounds)
    )
    if rounds == 1:
        d, e = parameters
        delta = (d, -d, d, -d, e, -e, e, -e)
    elif rounds == 2:
        a, b, e, f = parameters
        delta = (a, b, -a, -b, e, f, -e, -f)
    else:
        a, b, c, e, f, g = parameters
        delta = (a, b, c, -a, e, f, g, -e)

    delta = tuple(delta)
    related = tuple(state[i] + delta[i] for i in range(8))
    left_working = forward_working_bv(state, W, 0, rounds)
    right_working = forward_working_bv(related, W, 0, rounds)

    solver.add(z3.Or(*[p != _bv(0) for p in parameters]))
    solver.add(*[
        (right_working[i] - left_working[i]) == -delta[i]
        for i in range(8)
    ])

    return T3DifferentialCollisionQuery(
        rounds=rounds,
        schedule=W,
        state=state,
        parameters=parameters,
        delta=delta,
        solver=solver,
        solver_version=z3.get_version_string(),
    )


def solve_t3_differential_collision_query(
    query: T3DifferentialCollisionQuery,
) -> T3DifferentialCollisionResult:
    """Execute the differential query and recompress every SAT witness."""
    executed_formula = query.solver.to_smt2()
    executed_digest = _formula_digest(executed_formula)
    status = query.solver.check()

    if status == z3.unknown:
        return T3DifferentialCollisionResult(
            status="UNKNOWN",
            rounds=query.rounds,
            schedule=query.schedule,
            left_state=None,
            right_state=None,
            parameters=None,
            delta=None,
            common_output=None,
            reason_unknown=query.solver.reason_unknown(),
            formula_smt2=executed_formula,
            formula_sha256=executed_digest,
            solver_version=query.solver_version,
        )

    if status == z3.unsat:
        return T3DifferentialCollisionResult(
            status="NO_COLLISION_IN_ENCODED_T3_DOMAIN",
            rounds=query.rounds,
            schedule=query.schedule,
            left_state=None,
            right_state=None,
            parameters=None,
            delta=None,
            common_output=None,
            reason_unknown=None,
            formula_smt2=executed_formula,
            formula_sha256=executed_digest,
            solver_version=query.solver_version,
        )

    model = query.solver.model()
    left = tuple(
        model.eval(word, model_completion=True).as_long()
        for word in query.state
    )
    parameters = tuple(
        model.eval(word, model_completion=True).as_long()
        for word in query.parameters
    )
    delta = t3_delta_from_parameters(query.rounds, parameters)
    right = apply_modular_delta(left, delta)
    evaluation = evaluate_differential_pair(left, delta, query.schedule, query.rounds)

    if right == left or not evaluation.is_collision:
        raise DifferentialModelContractError(
            "Z3 differential witness failed distinct-state/full-compression verification"
        )
    if evaluation.right_state != right:
        raise DifferentialModelContractError("computed T3 related state is inconsistent")

    return T3DifferentialCollisionResult(
        status="DIFFERENTIAL_COLLISION_FOUND",
        rounds=query.rounds,
        schedule=query.schedule,
        left_state=left,
        right_state=right,
        parameters=parameters,
        delta=delta,
        common_output=evaluation.left_compression,
        reason_unknown=None,
        formula_smt2=executed_formula,
        formula_sha256=executed_digest,
        solver_version=query.solver_version,
    )
