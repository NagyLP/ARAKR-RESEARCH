#!/usr/bin/env python3
"""Descriptive analysis of ARAKR RDTSCP probe CSV; not a randomness or entropy test."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import statistics
from pathlib import Path
from typing import Any

from validate_cpu_timing_probe import validate


def _linear_quantile(sorted_values: list[int], probability: float) -> float:
    """Return a linearly interpolated quantile using position (n - 1) * p."""
    if not sorted_values:
        raise ValueError("Cannot compute a quantile for an empty sample")
    if not 0.0 <= probability <= 1.0:
        raise ValueError("probability must be between 0 and 1")
    if len(sorted_values) == 1:
        return float(sorted_values[0])
    position = (len(sorted_values) - 1) * probability
    lower = math.floor(position)
    upper = math.ceil(position)
    fraction = position - lower
    return sorted_values[lower] + (sorted_values[upper] - sorted_values[lower]) * fraction


def _lag1_autocorrelation(values: list[int]) -> float | None:
    """Descriptive lag-1 Pearson correlation; None when undefined."""
    if len(values) < 3:
        return None
    left_values = values[:-1]
    right_values = values[1:]
    left_mean = statistics.fmean(left_values)
    right_mean = statistics.fmean(right_values)
    left = [value - left_mean for value in left_values]
    right = [value - right_mean for value in right_values]
    left_energy = sum(value * value for value in left)
    right_energy = sum(value * value for value in right)
    denominator = math.sqrt(left_energy * right_energy)
    if denominator == 0.0:
        return None
    return sum(a * b for a, b in zip(left, right)) / denominator


def _read_metadata(metadata_path: Path) -> dict[str, str]:
    metadata: dict[str, str] = {}
    for line_number, raw_line in enumerate(metadata_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw_line:
            continue
        if "=" not in raw_line:
            raise ValueError(f"Malformed metadata line {line_number}: expected key=value")
        key, value = raw_line.split("=", 1)
        if not key:
            raise ValueError(f"Empty metadata key on line {line_number}")
        if key in metadata:
            raise ValueError(f"Duplicate metadata key {key!r} on line {line_number}")
        metadata[key] = value
    return metadata


def _metadata_integer(metadata: dict[str, str], key: str, *, minimum: int = 0) -> int:
    """Read a required integer sidecar field and enforce its lower bound."""
    raw_value = metadata.get(key)
    if raw_value is None:
        raise ValueError(f"Missing metadata field: {key}")
    try:
        value = int(raw_value)
    except ValueError as exc:
        raise ValueError(f"Metadata field {key!r} must be an integer") from exc
    if value < minimum:
        raise ValueError(f"Metadata field {key!r} must be >= {minimum}")
    return value


def _validate_metadata_consistency(
    metadata: dict[str, str],
    *,
    row_count: int,
    iterations_per_sample: int,
    working_set_bytes: int,
) -> None:
    """Verify that the sidecar describes the CSV that is actually being analyzed."""
    if metadata.get("schema") != "ARAKR-CPU-TIMING-PROBE-R1":
        raise ValueError("Unsupported or missing CPU timing metadata schema")
    if metadata.get("rdtscp_supported") != "true":
        raise ValueError("Metadata must confirm rdtscp_supported=true")
    if metadata.get("invariant_tsc_reported") not in {"true", "false"}:
        raise ValueError("Metadata invariant_tsc_reported must be true or false")
    if not metadata.get("cpu_brand", "").strip():
        raise ValueError("Metadata cpu_brand is missing or empty")
    if not metadata.get("timestamp_utc", "").strip():
        raise ValueError("Metadata timestamp_utc is missing or empty")

    declared_samples = _metadata_integer(metadata, "samples", minimum=1)
    declared_warmup = _metadata_integer(metadata, "warmup", minimum=0)
    declared_iterations = _metadata_integer(metadata, "iterations_per_sample", minimum=1)
    declared_working_set = _metadata_integer(metadata, "working_set_bytes", minimum=1)

    if declared_samples != row_count:
        raise ValueError(
            f"Metadata samples={declared_samples} does not match CSV row count={row_count}"
        )
    if declared_iterations != iterations_per_sample:
        raise ValueError(
            "Metadata iterations_per_sample does not match CSV iterations"
        )
    if declared_working_set != working_set_bytes:
        raise ValueError(
            "Metadata working_set_bytes does not match CSV working_set_bytes"
        )
    # Read and validate warmup even though it is not repeated in each CSV row.
    # This documents that the declared value is syntactically valid and non-negative.
    _ = declared_warmup


def analyze(path: Path) -> dict[str, Any]:
    """Validate and summarize one probe run without assigning entropy credit."""
    row_count = validate(path)
    metadata_path = Path(str(path) + ".meta.txt")
    metadata = _read_metadata(metadata_path)

    deltas: list[int] = []
    sample_indices: list[int] = []
    aux_matches: list[int] = []
    iterations_values: set[int] = set()
    working_set_values: set[int] = set()

    with path.open("r", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            sample_indices.append(int(row["sample_index"]))
            deltas.append(int(row["delta_ticks"]))
            aux_matches.append(int(row["aux_match"]))
            iterations_values.add(int(row["iterations"]))
            working_set_values.add(int(row["working_set_bytes"]))

    if sample_indices != list(range(row_count)):
        raise ValueError("sample_index values must be unique, ordered, and contiguous from zero")
    if len(iterations_values) != 1 or len(working_set_values) != 1:
        raise ValueError("Mixed iterations or working_set_bytes detected; analyze one probe configuration per file")

    iterations_per_sample = next(iter(iterations_values))
    working_set_bytes = next(iter(working_set_values))
    _validate_metadata_consistency(
        metadata,
        row_count=row_count,
        iterations_per_sample=iterations_per_sample,
        working_set_bytes=working_set_bytes,
    )

    ordered = sorted(deltas)
    median = statistics.median(ordered)
    q05 = _linear_quantile(ordered, 0.05)
    q25 = _linear_quantile(ordered, 0.25)
    q75 = _linear_quantile(ordered, 0.75)
    q95 = _linear_quantile(ordered, 0.95)
    unique_count = len(set(deltas))
    aux_mismatch_count = len(aux_matches) - sum(aux_matches)

    def rounded(value: float | None) -> float | None:
        return None if value is None else round(value, 12)

    return {
        "schema": "ARAKR-CPU-TIMING-ANALYSIS-R1",
        "input": {
            "csv_file": path.name,
            "csv_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "metadata_file": metadata_path.name,
            "metadata_sha256": hashlib.sha256(metadata_path.read_bytes()).hexdigest(),
        },
        "validation": {
            "structural_csv": "PASS",
            "sample_index_sequence": "PASS",
            "single_run_configuration": "PASS",
            "metadata_consistency": "PASS",
            "sample_count": row_count,
        },
        "measurement": {
            "timer": "RDTSCP TSC ticks",
            "quantity": "elapsed TSC ticks around a deterministic memory-access workload",
            "iterations_per_sample": iterations_per_sample,
            "working_set_bytes": working_set_bytes,
        },
        "statistics": {
            "count": row_count,
            "min_ticks": min(deltas),
            "max_ticks": max(deltas),
            "mean_ticks": rounded(statistics.fmean(deltas)),
            "median_ticks": median,
            "sample_stddev_ticks": rounded(statistics.stdev(deltas)) if row_count >= 2 else None,
            "p05_ticks": rounded(q05),
            "p25_ticks": rounded(q25),
            "p75_ticks": rounded(q75),
            "p95_ticks": rounded(q95),
            "iqr_ticks": rounded(q75 - q25),
            "median_absolute_deviation_ticks": statistics.median(abs(value - median) for value in deltas),
            "unique_delta_count": unique_count,
            "duplicate_sample_fraction": rounded((row_count - unique_count) / row_count),
            "zero_delta_count": sum(value == 0 for value in deltas),
            "lag1_autocorrelation": rounded(_lag1_autocorrelation(deltas)),
        },
        "diagnostics": {
            "aux_match_count": sum(aux_matches),
            "aux_mismatch_count": aux_mismatch_count,
            "aux_mismatch_fraction": rounded(aux_mismatch_count / row_count),
            "aux_interpretation": "Diagnostic only; AUX equality does not prove CPU affinity or absence of interference.",
        },
        "source_metadata": metadata,
        "assessment": {
            "randomness_test": "NOT_PERFORMED",
            "min_entropy": "NOT_ESTIMATED",
            "nist_sp_800_90b": "NOT_PERFORMED",
            "rng_or_key_output": "NOT_IMPLEMENTED",
            "security_claim": "NONE",
        },
        "limitations": [
            "Descriptive statistics only; this report is not a randomness test or entropy estimate.",
            "TSC ticks are not assumed to be core cycles or live core frequency.",
            "Observed variation may include scheduler, interrupt, cache, memory, migration, virtualization, power-management, and measurement effects.",
            "AUX mismatch is a diagnostic signal only; AUX equality does not prove the thread remained pinned.",
            "Entropy assessment requires source-specific raw-data analysis, restart testing, health tests, and an applicable SP 800-90B evaluation.",
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path, help="CSV output from cpu_timing_probe")
    parser.add_argument("--output", type=Path, help="Optional JSON report path; default writes to stdout")
    args = parser.parse_args()

    report = analyze(args.csv_file)
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
        print(f"PASS: analyzed {report['validation']['sample_count']} samples; report written to {args.output}")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
