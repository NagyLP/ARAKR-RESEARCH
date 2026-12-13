"""Deterministic fixed-point tracking for fixed-schedule SHA-256 compression."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Sequence
from cl007_multirc_probe import MASK, compress_r, forward_r, inverse_r

ZERO_STATE = (0,) * 8

@dataclass(frozen=True)
class FixedPointSnapshot:
    rounds: int
    state: tuple[int, ...]
    working_state: tuple[int, ...]
    compression_output: tuple[int, ...]
    schedule_prefix: tuple[int, ...]
    verified: bool

@dataclass(frozen=True)
class FixedPointComparison:
    rounds: int
    left_state: tuple[int, ...]
    right_state: tuple[int, ...]
    modular_delta: tuple[int, ...]
    xor_delta: tuple[int, ...]

def _normalise_schedule(schedule: Sequence[int], rounds: int) -> tuple[int, ...]:
    if type(rounds) is not int or not 0 <= rounds <= 64:
        raise ValueError("rounds must be an integer in [0, 64]")
    values = tuple(schedule)
    if len(values) < rounds:
        raise ValueError("schedule must contain at least rounds words")
    for index, value in enumerate(values[:rounds]):
        if type(value) is not int:
            raise TypeError(f"schedule[{index}] must be an integer")
    return tuple(value & MASK for value in values[:rounds])

def compute_fixed_point(schedule: Sequence[int], rounds: int) -> FixedPointSnapshot:
    """Compute H*=P_r^-1(0); verify P_r(H*)=0 and C_r(H*)=H*."""
    words = _normalise_schedule(schedule, rounds)
    state = inverse_r(ZERO_STATE, words, rounds)
    working = forward_r(state, words, rounds)
    output = compress_r(state, words, rounds)
    if working != ZERO_STATE or output != state:
        raise ArithmeticError("fixed-point construction failed forward verification")
    return FixedPointSnapshot(rounds, state, working, output, words, True)

def track_round_depths(schedule: Sequence[int],
                       round_counts: Sequence[int] = tuple(range(65))) -> tuple[FixedPointSnapshot, ...]:
    depths = tuple(round_counts)
    if not depths or len(set(depths)) != len(depths):
        raise ValueError("round_counts must be non-empty and contain no duplicates")
    if any(type(depth) is not int or not 0 <= depth <= 64 for depth in depths):
        raise ValueError("round counts must be integers in [0, 64]")
    return tuple(compute_fixed_point(schedule, depth) for depth in depths)

def compare_fixed_points(left_schedule: Sequence[int], right_schedule: Sequence[int],
                         rounds: int) -> FixedPointComparison:
    left = compute_fixed_point(left_schedule, rounds).state
    right = compute_fixed_point(right_schedule, rounds).state
    return FixedPointComparison(rounds, left, right,
        tuple((right[i] - left[i]) & MASK for i in range(8)),
        tuple(right[i] ^ left[i] for i in range(8)))

def build_fixed_point_alternate_preimage_query(schedule: Sequence[int], rounds: int,
                                               timeout_ms: int | None = None):
    """Build the existing exact QF_BV query for another preimage of H*.

    UNSAT is target-specific; it is not a global compression injectivity proof.
    """
    from cl007_bitvector import build_fixed_target_alternate_preimage_query
    snapshot = compute_fixed_point(schedule, rounds)
    return build_fixed_target_alternate_preimage_query(
        snapshot.state, snapshot.schedule_prefix, rounds, timeout_ms=timeout_ms)
