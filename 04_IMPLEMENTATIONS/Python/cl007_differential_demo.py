"""Run bounded, reproducible CL-007 differential and bidirectional controls.

The script preserves SAT/UNSAT/UNKNOWN. It is an experiment, not a unit test:
a timeout or UNKNOWN does not fail the workflow and is never promoted to UNSAT.
Executed formulae, statuses, timings and witnesses are written to an output
directory so the GitHub Actions artifact preserves the exact experiment record.
"""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import platform
import sys
import time
from dataclasses import asdict

from cl007_bitvector import (
    build_fixed_target_alternate_preimage_query,
    solve_fixed_target_alternate_preimage,
    verify_collision_pair,
)
from cl007_bidirectional import (
    build_bidirectional_fixed_target_alternate_preimage_query,
    solve_bidirectional_fixed_target_alternate_preimage,
)
from cl007_differential import (
    build_t3_differential_collision_query,
    solve_t3_differential_collision_query,
)
from cl007_multirc_probe import (
    COUNTEREXAMPLE_R1,
    COUNTEREXAMPLE_R2,
    K,
    abc_schedule,
)
from sha256_round_inverse import MASK32, SHA256_K, forward_round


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
    return result, elapsed_ms


def _archive_result(output_dir, name, result, elapsed_ms, timeout_ms):
    """Write the exact SMT-LIB formula and a machine-readable execution record."""
    payload = asdict(result)
    formula = payload.pop("formula_smt2")
    safe_name = name.lower().replace("/", "_")
    formula_name = safe_name + ".smt2"
    json_name = safe_name + ".json"

    (output_dir / formula_name).write_text(formula, encoding="utf-8")
    payload["experiment_name"] = name
    payload["elapsed_ms"] = round(elapsed_ms, 3)
    payload["timeout_ms"] = timeout_ms
    payload["formula_file"] = formula_name

    for key in (
        "left_state", "right_state", "delta", "parameters", "common_output",
        "target", "known_preimage", "alternate_preimage", "midpoint_state",
    ):
        if payload.get(key) is not None:
            payload[key + "_hex"] = _hex_words(payload[key])

    (output_dir / json_name).write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return payload


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Bounded CL-007 differential and bidirectional control searches"
    )
    parser.add_argument("--timeout-ms", type=int, default=10000)
    parser.add_argument("--include-r3", action="store_true", help="run the T3-constrained r=3 collision query")
    parser.add_argument("--r3-timeout-ms", type=int, default=60000, help="solver timeout for optional r=3 T3 query")
    parser.add_argument(
        "--output-dir",
        default="build/cl007-differential-results",
        help="directory for exact SMT-LIB formulae and JSON results",
    )
    parser.add_argument(
        "--source-revision",
        default=os.environ.get("GITHUB_SHA", "UNRECORDED"),
    )
    args = parser.parse_args()
    if args.timeout_ms <= 0:
        parser.error("--timeout-ms must be positive")
    if args.r3_timeout_ms <= 0:
        parser.error("--r3-timeout-ms must be positive")

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    schedule = abc_schedule()
    examples = [(1, COUNTEREXAMPLE_R1), (2, COUNTEREXAMPLE_R2)]
    if args.include_r3:
        examples.append((3, None))
    print("CL007 DIFFERENTIAL / BIDIRECTIONAL CONTROL EXPERIMENT")
    print("scope=free-start fixed-W/K compression, abc schedule")
    print("timeout_ms_default=%d" % args.timeout_ms)
    print("r3_timeout_ms=%s" % (args.r3_timeout_ms if args.include_r3 else "NOT_USED"))
    print("source_revision=%s" % args.source_revision)
    print("R3_COLLISION_SEARCH=%s" % ("ENABLED" if args.include_r3 else "NOT_RUN"))
    print("64_ROUND_INJECTIVITY_QUERY=NOT_RUN")

    records = []
    for rounds, example in examples:
        print("\nROUND_DEPTH=%d" % rounds)

        query_timeout_ms = args.r3_timeout_ms if rounds == 3 else args.timeout_ms
        differential_query = build_t3_differential_collision_query(
            schedule, rounds, timeout_ms=query_timeout_ms
        )
        differential_name = "T3_DIFFERENTIAL_UNCONSTRAINED_R%d" % rounds
        differential_result, elapsed = _timed(
            differential_name,
            lambda: solve_t3_differential_collision_query(differential_query),
        )
        records.append(_archive_result(
            output_dir, differential_name, differential_result, elapsed,
            query_timeout_ms,
        ))

        if differential_result.status == "DIFFERENTIAL_COLLISION_FOUND":
            print("%s: left=%s right=%s delta=%s output=%s" % (
                differential_name,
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
            print("%s: independent_round_impl=PASS bitvector_model=PASS" % differential_name)

        # The r=3 stage is deliberately limited to the global T3-constrained
        # collision query. Fixed-target/midpoint controls remain separate r=1/r=2 tests.
        if example is None:
            continue

        direct_query = build_fixed_target_alternate_preimage_query(
            example["H1"], schedule, rounds, timeout_ms=args.timeout_ms
        )
        direct_name = "DIRECT_FIXED_TARGET_R%d" % rounds
        direct_result, elapsed = _timed(
            direct_name,
            lambda: solve_fixed_target_alternate_preimage(direct_query),
        )
        records.append(_archive_result(
            output_dir, direct_name, direct_result, elapsed, args.timeout_ms
        ))
        if direct_result.alternate_preimage is not None:
            print("%s: alternate=%s" % (
                direct_name, json.dumps(_hex_words(direct_result.alternate_preimage))
            ))

        midpoint = rounds // 2
        bidirectional_query = build_bidirectional_fixed_target_alternate_preimage_query(
            example["H1"], schedule, rounds, midpoint,
            timeout_ms=args.timeout_ms,
        )
        bidirectional_name = "BIDIRECTIONAL_FIXED_TARGET_R%d_M%d" % (
            rounds, midpoint
        )
        bidirectional_result, elapsed = _timed(
            bidirectional_name,
            lambda: solve_bidirectional_fixed_target_alternate_preimage(
                bidirectional_query
            ),
        )
        records.append(_archive_result(
            output_dir, bidirectional_name, bidirectional_result,
            elapsed, args.timeout_ms
        ))
        if bidirectional_result.alternate_preimage is not None:
            print("%s: alternate=%s midpoint=%s" % (
                bidirectional_name,
                json.dumps(_hex_words(bidirectional_result.alternate_preimage)),
                json.dumps(_hex_words(bidirectional_result.midpoint_state)),
            ))

    manifest = {
        "schema": "ARAKR-CL007-DIFFERENTIAL-RESULTS-R1",
        "source_revision": args.source_revision,
        "scope": "free-start fixed-W/K reduced-round SHA-256 compression",
        "message_schedule_label": "single-block padded abc message",
        "timeout_ms_default_for_r1_r2_controls": args.timeout_ms,
        "r3_timeout_ms": args.r3_timeout_ms if args.include_r3 else None,
        "rounds_searched": [rounds for rounds, _ in examples],
        "python_version": sys.version,
        "platform": platform.platform(),
        "solver_version": records[0]["solver_version"] if records else None,
        "schedule_words_hex": _hex_words(schedule),
        "round_constants_hex": _hex_words(K),
        "results": records,
        "interpretation": (
            "SAT witnesses are reduced-round free-start compression collisions. "
            "UNKNOWN is not UNSAT. The r=3 search is included only when explicitly enabled. "
            "The 64-round injectivity query is not run by this script."
        ),
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print("ARCHIVE_DIR=%s" % output_dir)
    print("ARCHIVED_FORMULAE=%d" % len(records))
    print("R3_COLLISION_SEARCH=%s" % ("EXECUTED" if args.include_r3 else "NOT_RUN"))
    print("64_ROUND_INJECTIVITY_QUERY=NOT_RUN")
    print("EXPERIMENT_COMPLETED: all outcomes retained; UNKNOWN is not UNSAT")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
