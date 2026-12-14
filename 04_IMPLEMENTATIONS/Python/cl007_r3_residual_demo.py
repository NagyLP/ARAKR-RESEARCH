from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import platform
from pathlib import Path
import sys
import time

from cl007_reduced_residual_solver import (
    DEFAULT_KNOWN_STATE,
    build_fixed_target_r3_residual_query,
    solve_fixed_target_r3_residual_query,
)


def _hex_words(words):
    return [f"{value:08x}" for value in words]


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Preregistered r=3 fixed-target reduced-residual alternate-preimage query"
    )
    parser.add_argument("--timeout-ms", type=int, default=60000)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--source-revision", required=True)
    args = parser.parse_args()
    if args.timeout_ms != 60000:
        parser.error("R1 preregistration freezes timeout-ms at exactly 60000")

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    query = build_fixed_target_r3_residual_query(
        known_preimage=DEFAULT_KNOWN_STATE,
        timeout_ms=args.timeout_ms,
    )
    started = time.perf_counter()
    result = solve_fixed_target_r3_residual_query(query)
    elapsed_ms = (time.perf_counter() - started) * 1000.0

    formula_path = output_dir / "cl007_r3_fixed_target_residual.smt2"
    formula_path.write_text(result.formula_smt2, encoding="utf-8")
    formula_sha = hashlib.sha256(formula_path.read_bytes()).hexdigest()
    if formula_sha != result.formula_sha256:
        raise RuntimeError("formula archive hash mismatch")

    payload = asdict(result)
    payload.pop("formula_smt2")
    payload["known_preimage_hex"] = _hex_words(result.known_preimage)
    payload["target_hex"] = _hex_words(result.target)
    payload["known_free_words_hex"] = _hex_words(result.known_free_words)
    if result.alternate_preimage is not None:
        payload["alternate_preimage_hex"] = _hex_words(result.alternate_preimage)
    if result.alternate_free_words is not None:
        payload["alternate_free_words_hex"] = _hex_words(result.alternate_free_words)
    payload["elapsed_ms"] = round(elapsed_ms, 3)
    payload["timeout_ms"] = args.timeout_ms
    payload["experiment_id"] = "ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214"
    payload["source_revision"] = args.source_revision
    payload["formula_file"] = formula_path.name
    (output_dir / "result.json").write_text(
        json.dumps(payload, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )

    manifest = {
        "schema_version": "ARAKR-CL007-R3-RESIDUAL-MANIFEST-R1",
        "experiment_id": "ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214",
        "source_revision": args.source_revision,
        "python_version": sys.version,
        "platform": platform.platform(),
        "solver": result.solver_version,
        "timeout_ms": args.timeout_ms,
        "rounds": 3,
        "symbolic_bits": 96,
        "known_preimage_hex": _hex_words(result.known_preimage),
        "known_free_words_hex": _hex_words(result.known_free_words),
        "target_hex": _hex_words(result.target),
        "schedule_prefix_hex": _hex_words(result.schedule_prefix),
        "result_status": result.status,
        "reason_unknown": result.reason_unknown,
        "elapsed_ms": round(elapsed_ms, 3),
        "formula_file": formula_path.name,
        "formula_bytes": formula_path.stat().st_size,
        "formula_sha256": formula_sha,
    }
    (output_dir / "manifest.json").write_text(
        json.dumps(manifest, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        "CL007_R3_FIXED_TARGET_RESIDUAL: status=%s elapsed_ms=%.3f solver=%s "
        "timeout_ms=%d symbolic_bits=96 formula_sha256=%s"
        % (
            result.status, elapsed_ms, result.solver_version,
            args.timeout_ms, formula_sha,
        )
    )
    if result.reason_unknown:
        print("reason_unknown=" + result.reason_unknown)
    if result.status == "ALTERNATE_PREIMAGE_FOUND":
        print("known_state=" + " ".join(_hex_words(result.known_preimage)))
        print("alternate_state=" + " ".join(_hex_words(result.alternate_preimage)))
        print("common_output=" + " ".join(_hex_words(result.target)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
