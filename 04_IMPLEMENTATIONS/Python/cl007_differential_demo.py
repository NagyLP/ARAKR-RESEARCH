"""Run bounded, unconstrained CL-007 differential and bidirectional controls.

The script preserves SAT/UNSAT/UNKNOWN. It is an experiment, not a unit test:
a timeout or UNKNOWN does not fail the workflow and is never promoted to UNSAT.
"""
from __future__ import annotations

import argparse
import json
import time

from cl007_bitvector import (
    build_fixed_target_alternate_preimage_query,
    solve_fixed_target_alternate_preimage,
)
from cl007_bitvector import verify_collision_pair
from cl007_bidirectional import (
    build_bidirectional_fixed_target_alternate_preimage_query,
    solve_bidirectional_fixed_target_alternate_preimage,
)
from cl007_differential import (
    build_t3_differential_collision_query,
    solve_t3_differential_collision_query,
)
from sha256_round_inverse import MASK32, SHA256_K, forward_round
from cl007_multirc_probe import (
    COUNTEREXAMPLE_R1,
    COUNTEREXAMPLE_R2,
    abc_schedule,
)


def _hex_words(words):
    if words is None:
        return None
    return ["%08x" % value for value in words]


def _independent_compress_r(state, schedule, rounds):
    """Independent reduced-round forward implementation via sha256_round_inverse."""
    initial = tuple(value & MASK32 for value in state)
    working = initial
    for t in range(rounds):
        working = forward_round(working, schedule[t], SHA256_K[t])
    return tuple((initial[i] + working[i]) & MASK32 for i in range(8))


def _timed(name, operation):
    started = time.perf_counter()
    result = operation()
    elapsed_ms = (time.perf_counter() - started) * 1000.0
    print("%s: status=%s elapsed_ms=%.3f solver=%s formula_sha256=%s" % (
        name,
        result.status,
        elapsed_ms,
        result.solver_version,
        result.formula_sha256,
    ))
    if result.reason_unknown:
        print("%s: reason_unknown=%s" % (name, result.reason_unknown))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Bounded CL-007 differential and bidirectional control searches"
    )
    parser.add_argument("--timeout-ms", type=int, default=10000)
    args = parser.parse_args()
    if args.timeout_ms <= 0:
        parser.error("--timeout-ms must be positive")

    schedule = abc_schedule()
    examples = ((1, COUNTEREXAMPLE_R1), (2, COUNTEREXAMPLE_R2))
    print("CL007 DIFFERENTIAL / BIDIRECTIONAL CONTROL EXPERIMENT")
    print("scope=free-start fixed-W/K compression, abc schedule")
    print("timeout_ms_per_query=%d" % args.timeout_ms)
    print("no r=3 or 64-round search is run")

    for rounds, example in examples:
        print("\nROUND_DEPTH=%d" % rounds)

        differential_query = build_t3_differential_collision_query(
            schedule, rounds, timeout_ms=args.timeout_ms
        )
        differential_result = _timed(
            "T3_DIFFERENTIAL_UNCONSTRAINED_R%d" % rounds,
            lambda: solve_t3_differential_collision_query(differential_query),
        )
        if differential_result.status == "DIFFERENTIAL_COLLISION_FOUND":
            print("T3_DIFFERENTIAL_UNCONSTRAINED_R%d: left=%s right=%s delta=%s output=%s" % (
                rounds,
                json.dumps(_hex_words(differential_result.left_state)),
                json.dumps(_hex_words(differential_result.right_state)),
                json.dumps(_hex_words(differential_result.delta)),
                json.dumps(_hex_words(differential_result.common_output)),
            ))
            independent_left = _independent_compress_r(
                differential_result.left_state, schedule, rounds
            )
            independent_right = _independent_compress_r(
                differential_result.right_state, schedule, rounds
            )
            symbolic_output = verify_collision_pair(
                differential_result.left_state,
                differential_result.right_state,
                schedule,
                rounds,
            )
            if (
                independent_left != differential_result.common_output
                or independent_right != differential_result.common_output
                or symbolic_output != differential_result.common_output
            ):
                raise RuntimeError("new differential witness failed independent forward checks")
            print("T3_DIFFERENTIAL_UNCONSTRAINED_R%d: independent_round_impl=PASS bitvector_model=PASS" % rounds)

        direct_query = build_fixed_target_alternate_preimage_query(
            example["H1"], schedule, rounds, timeout_ms=args.timeout_ms
        )
        direct_result = _timed(
            "DIRECT_FIXED_TARGET_R%d" % rounds,
            lambda: solve_fixed_target_alternate_preimage(direct_query),
        )
        if direct_result.alternate_preimage is not None:
            print("DIRECT_FIXED_TARGET_R%d: alternate=%s" % (
                rounds, json.dumps(_hex_words(direct_result.alternate_preimage))
            ))

        midpoint = rounds // 2
        bidirectional_query = build_bidirectional_fixed_target_alternate_preimage_query(
            example["H1"], schedule, rounds, midpoint,
            timeout_ms=args.timeout_ms,
        )
        bidirectional_result = _timed(
            "BIDIRECTIONAL_FIXED_TARGET_R%d_M%d" % (rounds, midpoint),
            lambda: solve_bidirectional_fixed_target_alternate_preimage(
                bidirectional_query
            ),
        )
        if bidirectional_result.alternate_preimage is not None:
            print("BIDIRECTIONAL_FIXED_TARGET_R%d: alternate=%s midpoint=%s" % (
                rounds,
                json.dumps(_hex_words(bidirectional_result.alternate_preimage)),
                json.dumps(_hex_words(bidirectional_result.midpoint_state)),
            ))

    print("EXPERIMENT_COMPLETED: all outcomes retained; UNKNOWN is not UNSAT")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
