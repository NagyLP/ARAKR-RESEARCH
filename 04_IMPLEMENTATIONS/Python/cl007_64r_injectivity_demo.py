"""Run the preregistered global fixed-schedule 64-round two-state query.

The model covers all ordered pairs of distinct 256-bit chaining states for
one concrete full padded-abc schedule. It does not impose T3 constraints.
UNKNOWN/timeouts remain inconclusive and are archived without promotion.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import json
import os
from pathlib import Path
import platform
import sys
import time

from cl007_global_injectivity import (
    build_global_two_state_injectivity_query,
    solve_global_two_state_injectivity_query,
)
from cl007_multirc_probe import K, abc_schedule


def _hex_words(words):
    if words is None:
        return None
    return ["%08x" % value for value in words]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Bounded global 64-round fixed-schedule two-state collision query"
    )
    parser.add_argument("--timeout-ms", type=int, default=60000)
    parser.add_argument(
        "--output-dir",
        default="build/cl007-64r-injectivity",
        help="directory for exact SMT-LIB formula and JSON result",
    )
    parser.add_argument(
        "--source-revision",
        default=os.environ.get("GITHUB_SHA", "UNRECORDED"),
    )
    args = parser.parse_args()
    if args.timeout_ms <= 0:
        parser.error("--timeout-ms must be positive")

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    schedule = abc_schedule()

    print("CL007 GLOBAL TWO-STATE 64-ROUND QUERY")
    print("scope=free-start compression, fixed full padded-abc W/K schedule")
    print("rounds=64")
    print("symbolic_input_bits=512 (8 state words + 8 unrestricted difference words)")
    print("T3_RESTRICTION=NONE")
    print("timeout_ms=%d" % args.timeout_ms)
    print("source_revision=%s" % args.source_revision)

    query = build_global_two_state_injectivity_query(
        schedule, rounds=64, timeout_ms=args.timeout_ms
    )

    started = time.perf_counter()
    result = solve_global_two_state_injectivity_query(query)
    elapsed_ms = (time.perf_counter() - started) * 1000.0

    print(
        "GLOBAL_64R_TWO_STATE_QUERY: status=%s elapsed_ms=%.3f solver=%s formula_sha256=%s complete_domain_query=%s"
        % (
            result.status,
            elapsed_ms,
            result.solver_version,
            result.formula_sha256,
            result.complete_domain_query,
        )
    )
    if result.reason_unknown:
        print("GLOBAL_64R_TWO_STATE_QUERY: reason_unknown=%s" % result.reason_unknown)

    payload = asdict(result)
    formula = payload.pop("formula_smt2")
    formula_name = "cl007_global_64r_two_state.smt2"
    json_name = "cl007_global_64r_two_state.json"
    (output_dir / formula_name).write_text(formula, encoding="utf-8")

    for key in ("left_state", "right_state", "delta", "common_output"):
        if payload.get(key) is not None:
            payload[key + "_hex"] = _hex_words(payload[key])
    payload["experiment_name"] = "CL007_GLOBAL_64R_TWO_STATE"
    payload["elapsed_ms"] = round(elapsed_ms, 3)
    payload["formula_file"] = formula_name
    (output_dir / json_name).write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    manifest = {
        "schema": "ARAKR-CL007-64R-GLOBAL-TWO-STATE-R1",
        "source_revision": args.source_revision,
        "rounds": 64,
        "scope": "free-start 64-round SHA-256 compression, fixed full padded-abc W/K schedule",
        "message_schedule_label": "single-block padded abc message",
        "symbolic_input_bits": 512,
        "input_encoding": "H1 arbitrary 256-bit state; Delta arbitrary nonzero 256-bit difference; H2=H1+Delta mod 2^32",
        "collision_equation": "P64(H1+Delta)-P64(H1)=-Delta mod 2^32",
        "difference_restriction": "NONE; no T3 or reduced-round structural restriction",
        "timeout_ms": args.timeout_ms,
        "python_version": sys.version,
        "platform": platform.platform(),
        "solver_version": result.solver_version,
        "schedule_words_hex": _hex_words(schedule),
        "round_constants_hex": _hex_words(K),
        "result": {
            "status": result.status,
            "complete_domain_query": result.complete_domain_query,
            "elapsed_ms": round(elapsed_ms, 3),
            "reason_unknown": result.reason_unknown,
            "formula_file": formula_name,
            "result_file": json_name,
            "formula_sha256": result.formula_sha256,
        },
        "interpretation": (
            "COLLISION_FOUND is a fixed-schedule free-start 64-round compression witness. "
            "INJECTIVE_FOR_FIXED_SCHEDULE is a complete two-state UNSAT result for this one "
            "schedule only. UNKNOWN/timeout is inconclusive. No claim is made for all schedules, "
            "SHA-256d, message/digest collisions, Bitcoin or ECDLP."
        ),
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    print("ARCHIVE_DIR=%s" % output_dir)
    print("ARCHIVED_FORMULAE=1")
    print("T3_RESTRICTION=NONE")
    print("GLOBAL_64R_QUERY_COMPLETED: SAT/UNSAT/UNKNOWN semantics preserved")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
