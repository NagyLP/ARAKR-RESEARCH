#!/usr/bin/env python3
"""Structural validator for CPU timing probe output; does not test randomness or entropy."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path

EXPECTED_HEADER = [
    "sample_index",
    "tsc_start",
    "tsc_end",
    "delta_ticks",
    "aux_start",
    "aux_end",
    "aux_match",
    "iterations",
    "working_set_bytes",
]


def validate(path: Path) -> int:
    if not path.is_file():
        raise FileNotFoundError(path)

    with path.open("r", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != EXPECTED_HEADER:
            raise ValueError(f"Unexpected CSV header: {reader.fieldnames!r}")

        count = 0
        for line_number, row in enumerate(reader, start=2):
            try:
                start = int(row["tsc_start"])
                end = int(row["tsc_end"])
                delta = int(row["delta_ticks"])
                aux_start = int(row["aux_start"])
                aux_end = int(row["aux_end"])
                aux_match = int(row["aux_match"])
                int(row["sample_index"])
                int(row["iterations"])
                int(row["working_set_bytes"])
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid integer field on CSV line {line_number}") from exc

            if end < start or delta != end - start:
                raise ValueError(f"Inconsistent TSC delta on CSV line {line_number}")
            if aux_match not in (0, 1) or aux_match != int(aux_start == aux_end):
                raise ValueError(f"Inconsistent AUX flag on CSV line {line_number}")
            count += 1

    if count == 0:
        raise ValueError("CSV contains no measurement rows")

    metadata_path = Path(str(path) + ".meta.txt")
    if not metadata_path.is_file():
        raise FileNotFoundError(metadata_path)

    metadata = metadata_path.read_text(encoding="utf-8")
    required = (
        "schema=ARAKR-CPU-TIMING-PROBE-R1",
        "timer=RDTSCP TSC ticks",
        "security_status=instrumentation only; no entropy estimate, RNG, key, or cryptographic output",
    )
    for marker in required:
        if marker not in metadata:
            raise ValueError(f"Missing metadata marker: {marker}")

    return count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    count = validate(args.csv_file)
    print(f"PASS: {count} structurally valid samples; no entropy claim is made.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
