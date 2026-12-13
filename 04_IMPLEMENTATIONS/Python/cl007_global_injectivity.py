"""Exact global two-state collision query for fixed-W/K SHA-256 compression.

For C_r(H) = H + P_r(H) modulo 2**32, represent every ordered pair of
states as (H, Delta), with H2 = H + Delta. Requiring Delta != 0 and
P_r(H+Delta)-P_r(H)=-Delta is exactly equivalent to a collision.

No T3 restriction is used. At r=64 this is a full 512-bit symbolic
input pair for one concrete 64-word schedule. A timeout remains UNKNOWN.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from typing import Sequence

import z3

from cl007_bidirectional import forward_working_bv
from cl007_bitvector import verify_collision_pair
from cl007_multirc_probe import K, MASK, abc_schedule, compress_r
from sha256_round_inverse import MASK32, SHA256_K, forward_round


class GlobalInjectivityContractError(RuntimeError):
    """Raised when a SAT witness fails independent full-output verification."""


def _word(value: int, name: str) -> int:
    if type(value) is not int:
        raise TypeError("%s must be an integer" % name)
    return value & MASK


def _normalize_schedule(schedule: Sequence[int], rounds: int) -> tuple[int, ...]:
    if type(rounds) is not int or not 1 <= rounds <= 64:
        raise ValueError("rounds must be an integer in [1, 64]")
    values = tuple(_word(value, "schedule[%d]" % i) for i, value in enumerate(schedule))
    if len(values) < rounds:
        raise ValueError("schedule must contain at least %d words" % rounds)
    return values


def _bv(value: int) -> z3.BitVecNumRef:
    return z3.BitVecVal(value & MASK, 32)


def _formula_digest(formula: str) -> str:
    return hashlib.sha256(formula.encode("utf-8")).hexdigest()


def _independent_compress(
    state: Sequence[int], schedule: Sequence[int], rounds: int
) -> tuple[int, ...]:
    """Forward implementation via the separate sha256_round_inverse module."""
    initial = tuple(value & MASK32 for value in state)
    working = initial
    for t in range(rounds):
        working = forward_round(working, schedule[t], SHA256_K[t])
    return tuple((initial[i] + working[i]) & MASK32 for i in range(8))


@dataclass(frozen=True)
class GlobalTwoStateInjectivityQuery:
    rounds: int
    schedule: tuple[int, ...]
    state: tuple[z3.BitVecRef, ...]
    delta: tuple[z3.BitVecRef, ...]
    solver: z3.Solver
    base_assertions: tuple[z3.BoolRef, ...]
    timeout_ms: int
    solver_version: str


@dataclass(frozen=True)
class GlobalTwoStateInjectivityResult:
    status: str
    rounds: int
    schedule: tuple[int, ...]
    left_state: tuple[int, ...] | None
    right_state: tuple[int, ...] | None
    delta: tuple[int, ...] | None
    common_output: tuple[int, ...] | None
    reason_unknown: str | None
    formula_smt2: str
    formula_sha256: str
    complete_domain_query: bool
    timeout_ms: int
    solver_version: str


def build_global_two_state_injectivity_query(
    schedule: Sequence[int],
    rounds: int = 64,
    timeout_ms: int = 60000,
) -> GlobalTwoStateInjectivityQuery:
    """Build the complete two-state QF_BV query for one fixed schedule.

    There are 8 arbitrary 32-bit H words and 8 arbitrary 32-bit Delta words.
    Delta != 0 excludes identical states. H2=H+Delta covers every second
    state for every H, so no collision-difference restriction is imposed.
    """
    if type(timeout_ms) is not int or timeout_ms <= 0:
        raise ValueError("timeout_ms must be a positive integer")
    words = _normalize_schedule(schedule, rounds)

    solver = z3.Solver()
    solver.set(timeout=timeout_ms)
    state = tuple(
        z3.BitVec("cl007_global_r%d_state_%d" % (rounds, i), 32)
        for i in range(8)
    )
    delta = tuple(
        z3.BitVec("cl007_global_r%d_delta_%d" % (rounds, i), 32)
        for i in range(8)
    )
    related = tuple(state[i] + delta[i] for i in range(8))

    # A nonzero modular difference is equivalent to distinct input states.
    solver.add(z3.Or(*[word != _bv(0) for word in delta]))

    left_working = forward_working_bv(state, words, 0, rounds)
    right_working = forward_working_bv(related, words, 0, rounds)

    # C(H+Delta)-C(H) = Delta + P(H+Delta)-P(H).
    # Thus compression equality is exactly working-state difference = -Delta.
    solver.add(*[
        (right_working[i] - left_working[i]) == -delta[i]
        for i in range(8)
    ])

    base_assertions = tuple(solver.assertions())
    return GlobalTwoStateInjectivityQuery(
        rounds=rounds,
        schedule=words,
        state=state,
        delta=delta,
        solver=solver,
        base_assertions=base_assertions,
        timeout_ms=timeout_ms,
        solver_version=z3.get_version_string(),
    )


def solve_global_two_state_injectivity_query(
    query: GlobalTwoStateInjectivityQuery,
) -> GlobalTwoStateInjectivityResult:
    """Solve the complete pair query and independently verify every SAT witness."""
    formula = query.solver.to_smt2()
    digest = _formula_digest(formula)
    current_assertions = tuple(query.solver.assertions())
    complete_domain_query = (
        len(current_assertions) == len(query.base_assertions)
        and all(current.eq(base) for current, base in zip(current_assertions, query.base_assertions))
    )
    status = query.solver.check()

    if status == z3.unknown:
        return GlobalTwoStateInjectivityResult(
            status="UNKNOWN",
            rounds=query.rounds,
            schedule=query.schedule,
            left_state=None,
            right_state=None,
            delta=None,
            common_output=None,
            reason_unknown=query.solver.reason_unknown(),
            formula_smt2=formula,
            formula_sha256=digest,
            complete_domain_query=complete_domain_query,
            timeout_ms=query.timeout_ms,
            solver_version=query.solver_version,
        )

    if status == z3.unsat:
        return GlobalTwoStateInjectivityResult(
            status=(
                "INJECTIVE_FOR_FIXED_SCHEDULE"
                if complete_domain_query else "UNSAT_FOR_MODIFIED_QUERY"
            ),
            rounds=query.rounds,
            schedule=query.schedule,
            left_state=None,
            right_state=None,
            delta=None,
            common_output=None,
            reason_unknown=None,
            formula_smt2=formula,
            formula_sha256=digest,
            complete_domain_query=complete_domain_query,
            timeout_ms=query.timeout_ms,
            solver_version=query.solver_version,
        )

    model = query.solver.model()
    left = tuple(
        model.eval(word, model_completion=True).as_long()
        for word in query.state
    )
    difference = tuple(
        model.eval(word, model_completion=True).as_long()
        for word in query.delta
    )
    right = tuple((left[i] + difference[i]) & MASK for i in range(8))

    if not any(difference) or left == right:
        raise GlobalInjectivityContractError("solver returned a zero-difference pair")

    left_python = compress_r(left, query.schedule, query.rounds)
    right_python = compress_r(right, query.schedule, query.rounds)
    left_independent = _independent_compress(left, query.schedule, query.rounds)
    right_independent = _independent_compress(right, query.schedule, query.rounds)
    symbolic_output = verify_collision_pair(
        left, right, query.schedule, query.rounds
    )

    if not (
        left_python == right_python
        and left_independent == right_independent
        and left_python == left_independent
        and left_python == symbolic_output
    ):
        raise GlobalInjectivityContractError(
            "SAT pair failed Python / independent-round / BitVec recompression"
        )

    return GlobalTwoStateInjectivityResult(
        status="COLLISION_FOUND",
        rounds=query.rounds,
        schedule=query.schedule,
        left_state=left,
        right_state=right,
        delta=difference,
        common_output=left_python,
        reason_unknown=None,
        formula_smt2=formula,
        formula_sha256=digest,
        complete_domain_query=complete_domain_query,
        timeout_ms=query.timeout_ms,
        solver_version=query.solver_version,
    )


if __name__ == "__main__":
    # This module is intentionally an API. Use the paired demo for archived runs.
    raise SystemExit(
        "Use cl007_64r_injectivity_demo.py to create a reproducible experiment archive."
    )
