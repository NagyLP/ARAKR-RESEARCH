"""Run the preregistered CL-007 r=3 fixed-target 96-bit fiber query."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import platform
import sys
import time
from cl007_multirc_probe import abc_schedule
from cl007_r3_residual_search import build_r3_alternate_preimage_query, solve_r3_alternate_preimage_query

def _hex_state(state):
    return None if state is None else ["%08x" % word for word in state]

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout-ms", type=int, default=60000)
    parser.add_argument("--output-dir", default="build/cl007-r3-fixed-target-fiber")
    parser.add_argument("--source-revision", default=os.environ.get("GITHUB_SHA", "UNRECORDED"))
    args = parser.parse_args()
    if args.timeout_ms <= 0:
        parser.error("timeout-ms must be positive")
    schedule = abc_schedule()
    known = (0,) * 8
    query = build_r3_alternate_preimage_query(known, schedule, args.timeout_ms)
    started = time.perf_counter()
    result = solve_r3_alternate_preimage_query(query)
    elapsed_ms = (time.perf_counter() - started) * 1000.0
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "cl007_r3_fixed_target_fiber.smt2").write_text(result.formula_smt2, encoding="utf-8")
    payload = {
        "experiment_id": "ARAKR-CL007-R3-FIBER-20261213-R1",
        "source_revision": args.source_revision,
        "rounds": 3,
        "schedule_label": "first three words of canonical padded-abc SHA-256 schedule",
        "known_preimage": _hex_state(result.known_preimage),
        "target": _hex_state(result.target),
        "alternate_preimage": _hex_state(result.alternate_preimage),
        "alternate_free_words": _hex_state(result.alternate_free_words),
        "common_output": _hex_state(result.common_output),
        "status": result.status,
        "reason_unknown": result.reason_unknown,
        "timeout_ms": result.timeout_ms,
        "elapsed_ms_wrapper": round(elapsed_ms, 3),
        "solver_version": result.solver_version,
        "formula_sha256": result.formula_sha256,
        "formula_file": "cl007_r3_fixed_target_fiber.smt2",
        "symbolic_input_bits": 96,
        "target_scope": "one fixed target C3(0; padded-abc prefix), not a global r=3 injectivity query",
        "interpretation": "SAT means verified alternate preimage; UNSAT means unique only for this target; UNKNOWN is inconclusive.",
        "python_version": sys.version,
        "platform": platform.platform(),
    }
    (out / "result.json").write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    manifest = {
        "schema": "ARAKR-CL007-R3-FIXED-TARGET-FIBER-R1",
        "experiment_id": payload["experiment_id"],
        "source_revision": args.source_revision,
        "status": result.status,
        "formula_sha256": result.formula_sha256,
        "artifact_files": ["cl007_r3_fixed_target_fiber.smt2", "result.json"],
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("CL007_R3_FIXED_TARGET_FIBER: status=%s elapsed_ms=%.3f timeout_ms=%d solver=%s formula_sha256=%s" %
          (result.status, elapsed_ms, args.timeout_ms, result.solver_version, result.formula_sha256))
    if result.reason_unknown:
        print("reason_unknown=" + result.reason_unknown)
    print("ARCHIVE_DIR=%s" % out)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
