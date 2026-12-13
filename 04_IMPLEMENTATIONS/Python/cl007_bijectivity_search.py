"""Unified forward/reverse result handling for CL-007 bijectivity research."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Sequence
import z3
from cl007_bitvector import build_fixed_target_alternate_preimage_query, solve_fixed_target_alternate_preimage
from cl007_bidirectional import build_bidirectional_fixed_target_alternate_preimage_query, solve_bidirectional_fixed_target_alternate_preimage
from cl007_fixed_point_tracker import compute_fixed_point
from cl007_global_injectivity import build_global_two_state_injectivity_query, solve_global_two_state_injectivity_query
from cl007_r3_residual_search import build_r3_alternate_preimage_query, solve_r3_alternate_preimage_query
from cl007_multirc_probe import MASK, compress_r
from solver_result import BijectivitySummary, PreimageFiberSummary, summarize_fixed_target_result, summarize_global_pair_query

@dataclass(frozen=True)
class TwoWayFiberComparison:
    direct_result: Any
    midpoint_result: Any
    classification: str
    consistent: bool
    note: str

def summarize_r3_result(result: Any) -> PreimageFiberSummary:
    return summarize_fixed_target_result(result)

def run_two_way_fixed_target_search(known_preimage: Sequence[int], schedule: Sequence[int],
                                    rounds: int, split_round: int,
                                    timeout_ms: int = 10000,
                                    known_alternate_preimage: Sequence[int] | None = None) -> TwoWayFiberComparison:
    """Run direct and midpoint encodings for one target.

    If known_alternate_preimage is supplied, pin that already-known witness in
    both formulas as a cross-encoding regression control. Without a pinned
    witness, SAT/UNSAT/UNKNOWN are returned as observed, and no search is
    claimed to finish merely because the timeout is finite.
    """
    direct_query = build_fixed_target_alternate_preimage_query(
        known_preimage, schedule, rounds, timeout_ms=timeout_ms)
    midpoint_query = build_bidirectional_fixed_target_alternate_preimage_query(
        known_preimage, schedule, rounds, split_round, timeout_ms=timeout_ms)

    if known_alternate_preimage is not None:
        alternate = tuple(known_alternate_preimage)
        known = tuple(known_preimage)
        if len(alternate) != 8 or any(type(word) is not int for word in alternate):
            raise ValueError("known_alternate_preimage must contain eight integer words")
        alternate = tuple(word & MASK for word in alternate)
        if alternate == tuple(word & MASK for word in known):
            raise ValueError("known alternate preimage must differ from known_preimage")
        expected_output = compress_r(known, schedule, rounds)
        if compress_r(alternate, schedule, rounds) != expected_output:
            raise ValueError("known_alternate_preimage does not map to the fixed target")
        for query in (direct_query, midpoint_query):
            query.solver.add(*[
                query.candidate[i] == z3.BitVecVal(alternate[i], 32)
                for i in range(8)
            ])

    direct = solve_fixed_target_alternate_preimage(direct_query)
    midpoint = solve_bidirectional_fixed_target_alternate_preimage(midpoint_query)
    direct_status, midpoint_status = direct.status, midpoint.status
    positive = {"ALTERNATE_PREIMAGE_FOUND"}
    negative = {"NO_ALTERNATE_PREIMAGE_FOR_TARGET"}
    if direct_status in positive and midpoint_status in negative:
        return TwoWayFiberComparison(direct, midpoint, "UNKNOWN", False,
            "Equivalent target queries disagree: direct SAT, midpoint UNSAT.")
    if midpoint_status in positive and direct_status in negative:
        return TwoWayFiberComparison(direct, midpoint, "UNKNOWN", False,
            "Equivalent target queries disagree: midpoint SAT, direct UNSAT.")
    if direct_status in positive or midpoint_status in positive:
        return TwoWayFiberComparison(direct, midpoint, "MULTIPLE", True,
            "At least one independently recompressed alternate-preimage witness exists.")
    if direct_status in negative or midpoint_status in negative:
        return TwoWayFiberComparison(direct, midpoint, "UNIQUE", True,
            "At least one exact full-domain fixed-target query returned UNSAT.")
    return TwoWayFiberComparison(direct, midpoint, "UNKNOWN", True,
        "Both encodings remain unresolved; no fiber cardinality inference is made.")

def run_r3_fiber_search(known_preimage: Sequence[int], schedule: Sequence[int],
                        timeout_ms: int = 60000) -> PreimageFiberSummary:
    result = solve_r3_alternate_preimage_query(
        build_r3_alternate_preimage_query(known_preimage, schedule, timeout_ms))
    return summarize_r3_result(result)

def run_fixed_point_fiber_search(schedule: Sequence[int], rounds: int,
                                 timeout_ms: int = 60000) -> PreimageFiberSummary:
    fixed_point = compute_fixed_point(schedule, rounds)
    query = build_fixed_target_alternate_preimage_query(
        fixed_point.state, fixed_point.schedule_prefix, rounds, timeout_ms=timeout_ms)
    return summarize_fixed_target_result(solve_fixed_target_alternate_preimage(query))

def run_global_bijectivity_query(schedule: Sequence[int], rounds: int = 64,
                                 timeout_ms: int = 60000) -> BijectivitySummary:
    result = solve_global_two_state_injectivity_query(
        build_global_two_state_injectivity_query(schedule, rounds=rounds, timeout_ms=timeout_ms))
    return summarize_global_pair_query(
        result, equal_finite_cardinality=True,
        scope=f"free-start C_r over (Z/2^32Z)^8; fixed schedule; r={rounds}")
