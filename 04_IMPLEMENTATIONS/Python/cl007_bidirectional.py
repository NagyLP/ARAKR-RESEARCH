"""Exact bidirectional SHA-256 working-state constraints for CL-007.

The module models the fixed-W/K working-state permutation P_r, not the
feed-forward compression map. A compression preimage H for target C satisfies

    P_r(H) = C - H (mod 2**32).

For a split m, the two sides meet at round m:

    P_m(H) == P_{m:r}^{-1}(C - H).

This is an exact reformulation. It is not, by itself, a classical MITM speedup:
both halves still depend on the same unknown H.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from typing import Sequence

import z3

from cl007_multirc_probe import K, MASK, compress_r, forward_r, inverse_r


class BidirectionalModelContractError(RuntimeError):
    """Raised when a symbolic midpoint witness fails exact Python checks."""


def _word(value: int, name: str) -> int:
    if type(value) is not int:
        raise TypeError("%s must be an integer" % name)
    return value & MASK


def _normalize_state(state: Sequence[int], name: str = "state") -> tuple[int, ...]:
    values = tuple(state)
    if len(values) != 8:
        raise ValueError("%s must contain exactly eight words" % name)
    return tuple(_word(value, "%s[%d]" % (name, i)) for i, value in enumerate(values))


def _normalize_schedule(schedule: Sequence[int], end_round: int) -> tuple[int, ...]:
    if type(end_round) is not int or not 0 <= end_round <= 64:
        raise ValueError("end_round must be an integer in [0, 64]")
    values = tuple(_word(value, "schedule[%d]" % i) for i, value in enumerate(schedule))
    if len(values) < end_round:
        raise ValueError("schedule must contain at least end_round words")
    return values


def _require_word(value: z3.ExprRef, name: str) -> None:
    if not z3.is_bv(value) or value.size() != 32:
        raise TypeError("%s must be a 32-bit bit-vector expression" % name)


def _bv(value: int) -> z3.BitVecNumRef:
    return z3.BitVecVal(value & MASK, 32)


def _rotr(value: z3.BitVecRef, amount: int) -> z3.BitVecRef:
    return z3.RotateRight(value, amount)


def _big_sigma0(value: z3.BitVecRef) -> z3.BitVecRef:
    return _rotr(value, 2) ^ _rotr(value, 13) ^ _rotr(value, 22)


def _big_sigma1(value: z3.BitVecRef) -> z3.BitVecRef:
    return _rotr(value, 6) ^ _rotr(value, 11) ^ _rotr(value, 25)


def _choose(x: z3.BitVecRef, y: z3.BitVecRef, z: z3.BitVecRef) -> z3.BitVecRef:
    return (x & y) ^ ((~x) & z)


def _majority(x: z3.BitVecRef, y: z3.BitVecRef, z: z3.BitVecRef) -> z3.BitVecRef:
    return (x & y) ^ (x & z) ^ (y & z)


def forward_working_bv(
    state: Sequence[z3.BitVecRef],
    schedule: Sequence[int],
    start_round: int,
    end_round: int,
) -> tuple[z3.BitVecRef, ...]:
    """Apply working-state rounds [start_round, end_round), without feed-forward."""
    if len(state) != 8:
        raise ValueError("state must contain exactly eight expressions")
    words = tuple(state)
    for i, value in enumerate(words):
        _require_word(value, "state[%d]" % i)
    W = _normalize_schedule(schedule, end_round)
    if (
        type(start_round) is not int
        or start_round < 0
        or start_round > end_round
    ):
        raise ValueError("start_round must be in [0, end_round]")

    a, b, c, d, e, f, g, h = words
    for t in range(start_round, end_round):
        T1 = (
            h + _big_sigma1(e) + _choose(e, f, g) + _bv(K[t]) + _bv(W[t])
        )
        T2 = _big_sigma0(a) + _majority(a, b, c)
        a, b, c, d, e, f, g, h = (
            T1 + T2, a, b, c, d + T1, e, f, g
        )
    return (a, b, c, d, e, f, g, h)


def inverse_round_bv(
    output_state: Sequence[z3.BitVecRef],
    word: int,
    round_index: int,
) -> tuple[z3.BitVecRef, ...]:
    """Invert one working-state round using its exact W_t and K_t."""
    if type(round_index) is not int or not 0 <= round_index < 64:
        raise ValueError("round_index must be in [0, 63]")
    if len(output_state) != 8:
        raise ValueError("output_state must contain exactly eight expressions")
    out = tuple(output_state)
    for i, value in enumerate(out):
        _require_word(value, "output_state[%d]" % i)
    Wt = _bv(_word(word, "word"))

    ap, bp, cp, _dp, ep, fp, gp, hp = out
    a, b, c = bp, cp, _dp
    e, f, g = fp, gp, hp
    T2 = _big_sigma0(a) + _majority(a, b, c)
    T1 = ap - T2
    d = ep - T1
    h = T1 - _big_sigma1(e) - _choose(e, f, g) - _bv(K[round_index]) - Wt
    return (a, b, c, d, e, f, g, h)


def inverse_working_bv(
    output_state: Sequence[z3.BitVecRef],
    schedule: Sequence[int],
    start_round: int,
    end_round: int,
) -> tuple[z3.BitVecRef, ...]:
    """Invert the working-state rounds [start_round, end_round), in reverse."""
    if type(start_round) is not int or type(end_round) is not int:
        raise TypeError("round bounds must be integers")
    if not 0 <= start_round <= end_round <= 64:
        raise ValueError("round bounds must satisfy 0 <= start <= end <= 64")
    W = _normalize_schedule(schedule, end_round)
    state = tuple(output_state)
    if len(state) != 8:
        raise ValueError("output_state must contain exactly eight expressions")
    for i, value in enumerate(state):
        _require_word(value, "output_state[%d]" % i)
    for t in range(end_round - 1, start_round - 1, -1):
        state = inverse_round_bv(state, W[t], t)
    return state


@dataclass(frozen=True)
class BidirectionalAlternatePreimageQuery:
    rounds: int
    split_round: int
    schedule: tuple[int, ...]
    known_preimage: tuple[int, ...]
    target: tuple[int, ...]
    candidate: tuple[z3.BitVecRef, ...]
    solver: z3.Solver
    solver_version: str


@dataclass(frozen=True)
class BidirectionalAlternatePreimageResult:
    status: str
    rounds: int
    split_round: int
    target: tuple[int, ...]
    known_preimage: tuple[int, ...]
    alternate_preimage: tuple[int, ...] | None
    midpoint_state: tuple[int, ...] | None
    reason_unknown: str | None
    formula_smt2: str
    formula_sha256: str
    solver_version: str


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


def build_bidirectional_fixed_target_alternate_preimage_query(
    known_preimage: Sequence[int],
    schedule: Sequence[int],
    rounds: int,
    split_round: int,
    timeout_ms: int | None = None,
) -> BidirectionalAlternatePreimageQuery:
    """Build a fixed-target alternate-preimage query with an explicit midpoint.

    The query searches the full 256-bit chaining-state domain. The two sides
    meet at split_round. This changes the formula's structure, not its logical
    domain or guaranteed complexity.
    """
    if type(rounds) is not int or not 1 <= rounds <= 64:
        raise ValueError("rounds must be an integer in [1, 64]")
    if type(split_round) is not int or not 0 <= split_round <= rounds:
        raise ValueError("split_round must be in [0, rounds]")
    known = _normalize_state(known_preimage, "known_preimage")
    W = _normalize_schedule(schedule, rounds)
    target = compress_r(known, W, rounds)

    solver = _new_solver(timeout_ms)
    candidate = tuple(
        z3.BitVec("cl007_bidir_r%d_m%d_candidate_%d" % (rounds, split_round, i), 32)
        for i in range(8)
    )
    final_working = tuple(_bv(target[i]) - candidate[i] for i in range(8))
    forward_midpoint = forward_working_bv(candidate, W, 0, split_round)
    backward_midpoint = inverse_working_bv(final_working, W, split_round, rounds)

    solver.add(*[
        forward_midpoint[i] == backward_midpoint[i]
        for i in range(8)
    ])
    solver.add(z3.Or(*[
        candidate[i] != _bv(known[i])
        for i in range(8)
    ]))

    return BidirectionalAlternatePreimageQuery(
        rounds=rounds,
        split_round=split_round,
        schedule=W,
        known_preimage=known,
        target=target,
        candidate=candidate,
        solver=solver,
        solver_version=z3.get_version_string(),
    )


def solve_bidirectional_fixed_target_alternate_preimage(
    query: BidirectionalAlternatePreimageQuery,
) -> BidirectionalAlternatePreimageResult:
    """Execute the query and verify every SAT witness with exact Python maps."""
    executed_formula = query.solver.to_smt2()
    executed_digest = _formula_digest(executed_formula)
    status = query.solver.check()

    if status == z3.unknown:
        return BidirectionalAlternatePreimageResult(
            status="UNKNOWN",
            rounds=query.rounds,
            split_round=query.split_round,
            target=query.target,
            known_preimage=query.known_preimage,
            alternate_preimage=None,
            midpoint_state=None,
            reason_unknown=query.solver.reason_unknown(),
            formula_smt2=executed_formula,
            formula_sha256=executed_digest,
            solver_version=query.solver_version,
        )

    if status == z3.unsat:
        return BidirectionalAlternatePreimageResult(
            status="NO_ALTERNATE_PREIMAGE_FOR_TARGET",
            rounds=query.rounds,
            split_round=query.split_round,
            target=query.target,
            known_preimage=query.known_preimage,
            alternate_preimage=None,
            midpoint_state=None,
            reason_unknown=None,
            formula_smt2=executed_formula,
            formula_sha256=executed_digest,
            solver_version=query.solver_version,
        )

    model = query.solver.model()
    alternate = tuple(
        model.eval(word, model_completion=True).as_long()
        for word in query.candidate
    )
    if alternate == query.known_preimage:
        raise BidirectionalModelContractError("solver returned the excluded known state")

    compressed = compress_r(alternate, query.schedule, query.rounds)
    if compressed != query.target:
        raise BidirectionalModelContractError(
            "bidirectional SAT witness failed Python compression verification"
        )

    final_working = tuple(
        (query.target[i] - alternate[i]) & MASK for i in range(8)
    )
    if inverse_r(final_working, query.schedule, query.rounds) != alternate:
        raise BidirectionalModelContractError(
            "bidirectional SAT witness failed full inverse working-state verification"
        )

    midpoint = forward_r(alternate, query.schedule, query.split_round)
    suffix_state = tuple(final_working)
    # Independently walk only the suffix backwards, preserving the global K index.
    from sha256_round_inverse import inverse_round
    for t in range(query.rounds - 1, query.split_round - 1, -1):
        suffix_state = inverse_round(suffix_state, query.schedule[t], K[t])
    if midpoint != suffix_state:
        raise BidirectionalModelContractError(
            "forward and backward Python midpoint states do not match"
        )

    return BidirectionalAlternatePreimageResult(
        status="ALTERNATE_PREIMAGE_FOUND",
        rounds=query.rounds,
        split_round=query.split_round,
        target=query.target,
        known_preimage=query.known_preimage,
        alternate_preimage=alternate,
        midpoint_state=midpoint,
        reason_unknown=None,
        formula_smt2=executed_formula,
        formula_sha256=executed_digest,
        solver_version=query.solver_version,
    )
