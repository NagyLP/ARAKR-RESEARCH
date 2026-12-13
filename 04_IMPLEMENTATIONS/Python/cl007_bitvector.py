"""Exact 32-bit Z3 bit-vector model of fixed-schedule SHA-256 compression rounds.

ID: ARAKR-CL007-BITVECTOR-R1

Scope:
- Free-start SHA-256 compression.
- Fixed schedule words and SHA-256 round constants.
- 32-bit bit-vector semantics for all word arithmetic and Boolean operations.
- r=1..64 forward compression model.
- Fixed-target alternate-preimage query builder.

The Python implementation in cl007_multirc_probe.py is the reference oracle.
This module is a symbolic encoding, not an accepted cryptographic attack.
No r=3 collision or 64-round injectivity result is implied.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from typing import Sequence

import z3

from cl007_multirc_probe import (
    K,
    MASK,
    abc_schedule,
    compress_r,
    COUNTEREXAMPLE_R1,
    COUNTEREXAMPLE_R2,
)


WORD_BITS = 32
WORD_SORT = z3.BitVecSort(WORD_BITS)


class BitVectorModelContractError(RuntimeError):
    """Raised when the symbolic model disagrees with the Python reference."""


@dataclass(frozen=True)
class FixedTargetAlternatePreimageQuery:
    rounds: int
    schedule: tuple[int, ...]
    known_preimage: tuple[int, ...]
    target: tuple[int, ...]
    candidate: tuple[z3.BitVecRef, ...]
    solver: z3.Solver
    formula_smt2: str
    formula_sha256: str
    solver_version: str


@dataclass(frozen=True)
class FixedTargetAlternatePreimageResult:
    status: str  # ALTERNATE_PREIMAGE_FOUND | NO_ALTERNATE_PREIMAGE_FOR_TARGET | UNKNOWN
    rounds: int
    target: tuple[int, ...]
    known_preimage: tuple[int, ...]
    alternate_preimage: tuple[int, ...] | None
    reason_unknown: str | None
    formula_smt2: str
    formula_sha256: str
    solver_version: str


def _word(value: int, name: str) -> int:
    if type(value) is not int:
        raise TypeError("%s must be an integer" % name)
    return value & MASK


def _normalize_state(state: Sequence[int], name: str = "state") -> tuple[int, ...]:
    values = tuple(state)
    if len(values) != 8:
        raise ValueError("%s must contain exactly eight words" % name)
    return tuple(_word(value, "%s[%d]" % (name, i)) for i, value in enumerate(values))


def _normalize_schedule(schedule: Sequence[int], rounds: int) -> tuple[int, ...]:
    if type(rounds) is not int or rounds < 1 or rounds > 64:
        raise ValueError("rounds must be an integer in [1, 64]")
    values = tuple(_word(value, "schedule[%d]" % i) for i, value in enumerate(schedule))
    if len(values) < rounds:
        raise ValueError("schedule must contain at least %d words" % rounds)
    return values


def _require_word_expression(value: z3.ExprRef, name: str) -> None:
    if not z3.is_bv(value) or value.size() != WORD_BITS:
        raise TypeError("%s must be a 32-bit bit-vector expression" % name)


def _bv(value: int) -> z3.BitVecNumRef:
    return z3.BitVecVal(value & MASK, WORD_BITS)


def _rotr(value: z3.BitVecRef, amount: int) -> z3.BitVecRef:
    return z3.RotateRight(value, amount)


def big_sigma0_bv(value: z3.BitVecRef) -> z3.BitVecRef:
    _require_word_expression(value, "value")
    return _rotr(value, 2) ^ _rotr(value, 13) ^ _rotr(value, 22)


def big_sigma1_bv(value: z3.BitVecRef) -> z3.BitVecRef:
    _require_word_expression(value, "value")
    return _rotr(value, 6) ^ _rotr(value, 11) ^ _rotr(value, 25)


def choose_bv(x: z3.BitVecRef, y: z3.BitVecRef, z: z3.BitVecRef) -> z3.BitVecRef:
    _require_word_expression(x, "x")
    _require_word_expression(y, "y")
    _require_word_expression(z, "z")
    return (x & y) ^ ((~x) & z)


def majority_bv(x: z3.BitVecRef, y: z3.BitVecRef, z: z3.BitVecRef) -> z3.BitVecRef:
    _require_word_expression(x, "x")
    _require_word_expression(y, "y")
    _require_word_expression(z, "z")
    return (x & y) ^ (x & z) ^ (y & z)


def compress_bv(
    state: Sequence[z3.BitVecRef],
    schedule: Sequence[int],
    rounds: int,
) -> tuple[z3.BitVecRef, ...]:
    """Return exact 8-word feed-forward compression expressions.

    All additions are Z3 32-bit bit-vector additions and therefore wrap modulo
    2**32. Rotation, XOR, AND and NOT are width-preserving bit-vector operators.
    The schedule and SHA-256 K constants are fixed concrete 32-bit words.
    """
    words = tuple(state)
    if len(words) != 8:
        raise ValueError("state must contain exactly eight expressions")
    for index, value in enumerate(words):
        _require_word_expression(value, "state[%d]" % index)
    W = _normalize_schedule(schedule, rounds)

    a, b, c, d, e, f, g, h = words
    for t in range(rounds):
        T1 = (
            h
            + big_sigma1_bv(e)
            + choose_bv(e, f, g)
            + _bv(K[t])
            + _bv(W[t])
        )
        T2 = big_sigma0_bv(a) + majority_bv(a, b, c)
        a, b, c, d, e, f, g, h = (
            T1 + T2,
            a,
            b,
            c,
            d + T1,
            e,
            f,
            g,
        )

    initial = words
    working = (a, b, c, d, e, f, g, h)
    return tuple(initial[i] + working[i] for i in range(8))


def evaluate_compress_bv(
    state: Sequence[int],
    schedule: Sequence[int],
    rounds: int,
) -> tuple[int, ...]:
    """Evaluate the symbolic bit-vector model on a concrete eight-word state."""
    state32 = _normalize_state(state)
    W = _normalize_schedule(schedule, rounds)
    symbolic_input = tuple(_bv(value) for value in state32)
    symbolic_output = compress_bv(symbolic_input, W, rounds)
    output: list[int] = []
    for expression in symbolic_output:
        reduced = z3.simplify(expression)
        if not z3.is_bv_value(reduced):
            raise BitVectorModelContractError(
                "concrete bit-vector expression did not simplify to a word"
            )
        output.append(reduced.as_long())
    return tuple(output)


def verify_forward_equivalence(
    state: Sequence[int],
    schedule: Sequence[int],
    rounds: int,
) -> tuple[int, ...]:
    """Compare one symbolic output against the Python reference implementation."""
    state32 = _normalize_state(state)
    W = _normalize_schedule(schedule, rounds)
    symbolic = evaluate_compress_bv(state32, W, rounds)
    reference = compress_r(state32, W, rounds)
    if symbolic != reference:
        raise BitVectorModelContractError(
            "r=%d symbolic/Python mismatch: bit-vector=%r Python=%r"
            % (rounds, symbolic, reference)
        )
    return symbolic


def _formula_digest(formula: str) -> str:
    return hashlib.sha256(formula.encode("utf-8")).hexdigest()


def _new_solver(timeout_ms: int | None) -> z3.Solver:
    if timeout_ms is not None:
        if type(timeout_ms) is not int or timeout_ms <= 0:
            raise ValueError("timeout_ms must be a positive integer")
    solver = z3.Solver()
    if timeout_ms is not None:
        solver.set(timeout=timeout_ms)
    return solver


def build_fixed_target_alternate_preimage_query(
    known_preimage: Sequence[int],
    schedule: Sequence[int],
    rounds: int,
    timeout_ms: int | None = None,
) -> FixedTargetAlternatePreimageQuery:
    """Build the exact 32-bit QF_BV query for another preimage of a known target.

    The known preimage is checked through the Python reference first. The solver
    then searches the full 256-bit chaining-state domain for a distinct state
    with the same fixed-schedule compression output. UNSAT therefore applies
    only to this target, schedule and round count.
    """
    known = _normalize_state(known_preimage, "known_preimage")
    W = _normalize_schedule(schedule, rounds)
    target = compress_r(known, W, rounds)

    solver = _new_solver(timeout_ms)
    candidate = tuple(
        z3.BitVec("cl007_r%d_candidate_%d" % (rounds, i), WORD_BITS)
        for i in range(8)
    )
    symbolic_output = compress_bv(candidate, W, rounds)
    solver.add(
        *[
            symbolic_output[i] == _bv(target[i])
            for i in range(8)
        ]
    )
    solver.add(
        z3.Or(
            *[
                candidate[i] != _bv(known[i])
                for i in range(8)
            ]
        )
    )
    formula = solver.to_smt2()

    return FixedTargetAlternatePreimageQuery(
        rounds=rounds,
        schedule=W,
        known_preimage=known,
        target=target,
        candidate=candidate,
        solver=solver,
        formula_smt2=formula,
        formula_sha256=_formula_digest(formula),
        solver_version=z3.get_version_string(),
    )


def solve_fixed_target_alternate_preimage(
    query: FixedTargetAlternatePreimageQuery,
) -> FixedTargetAlternatePreimageResult:
    """Run a fixed-target search and retain SAT/UNSAT/UNKNOWN without promotion."""
    # Capture the exact formula after any caller-added constraints.
    executed_formula = query.solver.to_smt2()
    executed_formula_sha256 = _formula_digest(executed_formula)
    result = query.solver.check()

    if result == z3.unknown:
        return FixedTargetAlternatePreimageResult(
            status="UNKNOWN",
            rounds=query.rounds,
            target=query.target,
            known_preimage=query.known_preimage,
            alternate_preimage=None,
            reason_unknown=query.solver.reason_unknown(),
            formula_smt2=executed_formula,
            formula_sha256=executed_formula_sha256,
            solver_version=query.solver_version,
        )

    if result == z3.unsat:
        return FixedTargetAlternatePreimageResult(
            status="NO_ALTERNATE_PREIMAGE_FOR_TARGET",
            rounds=query.rounds,
            target=query.target,
            known_preimage=query.known_preimage,
            alternate_preimage=None,
            reason_unknown=None,
            formula_smt2=executed_formula,
            formula_sha256=executed_formula_sha256,
            solver_version=query.solver_version,
        )

    model = query.solver.model()
    witness = tuple(
        model.eval(word, model_completion=True).as_long()
        for word in query.candidate
    )
    if witness == query.known_preimage:
        raise BitVectorModelContractError("solver returned the excluded known preimage")

    symbolic_values = tuple(
        model.eval(expr, model_completion=True).as_long()
        for expr in compress_bv(query.candidate, query.schedule, query.rounds)
    )
    python_values = compress_r(witness, query.schedule, query.rounds)
    if symbolic_values != query.target or python_values != query.target:
        raise BitVectorModelContractError(
            "alternate-preimage witness failed symbolic/Python forward verification"
        )

    return FixedTargetAlternatePreimageResult(
        status="ALTERNATE_PREIMAGE_FOUND",
        rounds=query.rounds,
        target=query.target,
        known_preimage=query.known_preimage,
        alternate_preimage=witness,
        reason_unknown=None,
        formula_smt2=executed_formula,
            formula_sha256=executed_formula_sha256,
        solver_version=query.solver_version,
    )


def verify_collision_pair(
    left: Sequence[int],
    right: Sequence[int],
    schedule: Sequence[int],
    rounds: int,
) -> tuple[int, ...]:
    """Verify a distinct pair through both Python and symbolic forward models."""
    left32 = _normalize_state(left, "left")
    right32 = _normalize_state(right, "right")
    if left32 == right32:
        raise ValueError("collision states must be distinct")
    W = _normalize_schedule(schedule, rounds)
    left_output = verify_forward_equivalence(left32, W, rounds)
    right_output = verify_forward_equivalence(right32, W, rounds)
    if left_output != right_output:
        raise ValueError("states do not collide under the declared fixed schedule")
    return left_output
