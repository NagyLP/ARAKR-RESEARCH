from __future__ import annotations

import csv
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from analyze_cpu_timing_probe import analyze


HEADER = [
    "sample_index", "tsc_start", "tsc_end", "delta_ticks",
    "aux_start", "aux_end", "aux_match", "iterations", "working_set_bytes",
]


class CpuTimingAnalysisTests(unittest.TestCase):
    def make_run(
        self,
        deltas: list[int],
        *,
        indices: list[int] | None = None,
        iterations: list[int] | None = None,
    ) -> Path:
        root = Path(self.temp_dir.name)
        path = root / "samples.csv"
        indices = indices if indices is not None else list(range(len(deltas)))
        iterations = iterations if iterations is not None else [64] * len(deltas)
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(HEADER)
            for i, delta in enumerate(deltas):
                start = 1000 + i * 100
                aux_start = 7
                aux_end = 8 if i == 1 else 7
                writer.writerow([
                    indices[i], start, start + delta, delta,
                    aux_start, aux_end, int(aux_start == aux_end),
                    iterations[i], 16384,
                ])
        Path(str(path) + ".meta.txt").write_text(
            "schema=ARAKR-CPU-TIMING-PROBE-R1\n"
            "timestamp_utc=2026-12-07T00:00:00Z\n"
            "cpu_brand=Test CPU\n"
            "rdtscp_supported=true\n"
            "invariant_tsc_reported=true\n"
            f"samples={len(deltas)}\n"
            "warmup=10\n"
            "iterations_per_sample=64\n"
            "working_set_bytes=16384\n"
            "timer=RDTSCP TSC ticks\n"
            "security_status=instrumentation only; no entropy estimate, RNG, key, or cryptographic output\n",
            encoding="utf-8",
        )
        return path

    def metadata_path(self) -> Path:
        return Path(self.temp_dir.name) / "samples.csv.meta.txt"

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_statistics_and_explicit_non_entropy_status(self) -> None:
        report = analyze(self.make_run([10, 20, 20, 40]))
        stats = report["statistics"]
        self.assertEqual(stats["count"], 4)
        self.assertEqual(stats["min_ticks"], 10)
        self.assertEqual(stats["max_ticks"], 40)
        self.assertEqual(stats["mean_ticks"], 22.5)
        self.assertEqual(stats["median_ticks"], 20)
        self.assertEqual(stats["p05_ticks"], 11.5)
        self.assertEqual(stats["p25_ticks"], 17.5)
        self.assertEqual(stats["p75_ticks"], 25.0)
        self.assertEqual(stats["p95_ticks"], 37.0)
        self.assertEqual(stats["unique_delta_count"], 3)
        self.assertEqual(stats["duplicate_sample_fraction"], 0.25)
        self.assertEqual(report["validation"]["metadata_consistency"], "PASS")
        csv_path = Path(self.temp_dir.name) / "samples.csv"
        self.assertEqual(report["input"]["csv_sha256"], hashlib.sha256(csv_path.read_bytes()).hexdigest())
        self.assertEqual(len(report["input"]["metadata_sha256"]), 64)
        self.assertEqual(report["assessment"]["min_entropy"], "NOT_ESTIMATED")
        self.assertEqual(report["assessment"]["security_claim"], "NONE")
        json.dumps(report)

    def test_lag_one_autocorrelation_for_linear_sequence(self) -> None:
        report = analyze(self.make_run([1, 2, 3, 4]))
        self.assertEqual(report["statistics"]["lag1_autocorrelation"], 1.0)

    def test_aux_mismatch_is_only_a_diagnostic(self) -> None:
        report = analyze(self.make_run([10, 11, 12]))
        self.assertEqual(report["diagnostics"]["aux_mismatch_count"], 1)
        self.assertIn("does not prove", report["diagnostics"]["aux_interpretation"])

    def test_rejects_non_contiguous_sample_indices(self) -> None:
        with self.assertRaisesRegex(ValueError, "contiguous"):
            analyze(self.make_run([10, 20, 30], indices=[0, 2, 3]))

    def test_rejects_mixed_workload_configuration(self) -> None:
        with self.assertRaisesRegex(ValueError, "Mixed iterations"):
            analyze(self.make_run([10, 20, 30], iterations=[64, 128, 64]))

    def test_single_sample_has_undefined_stddev_and_autocorrelation(self) -> None:
        report = analyze(self.make_run([123]))
        self.assertIsNone(report["statistics"]["sample_stddev_ticks"])
        self.assertIsNone(report["statistics"]["lag1_autocorrelation"])

    def test_rejects_invalid_structure_before_analysis(self) -> None:
        path = self.make_run([10, 20])
        content = path.read_text(encoding="utf-8").replace(",20,", ",19,", 1)
        path.write_text(content, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Inconsistent TSC delta"):
            analyze(path)

    def test_rejects_metadata_sample_count_mismatch(self) -> None:
        self.make_run([10, 20, 30])
        content = self.metadata_path().read_text(encoding="utf-8").replace("samples=3", "samples=4")
        self.metadata_path().write_text(content, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "does not match CSV row count"):
            analyze(Path(self.temp_dir.name) / "samples.csv")

    def test_rejects_metadata_iterations_mismatch(self) -> None:
        path = self.make_run([10, 20, 30])
        content = self.metadata_path().read_text(encoding="utf-8").replace("iterations_per_sample=64", "iterations_per_sample=128")
        self.metadata_path().write_text(content, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "iterations_per_sample"):
            analyze(path)

    def test_rejects_metadata_working_set_mismatch(self) -> None:
        path = self.make_run([10, 20, 30])
        content = self.metadata_path().read_text(encoding="utf-8").replace("working_set_bytes=16384", "working_set_bytes=32768")
        self.metadata_path().write_text(content, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "working_set_bytes"):
            analyze(path)

    def test_rejects_sidecar_without_rdtscp_capability(self) -> None:
        path = self.make_run([10, 20, 30])
        content = self.metadata_path().read_text(encoding="utf-8").replace("rdtscp_supported=true", "rdtscp_supported=false")
        self.metadata_path().write_text(content, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "rdtscp_supported=true"):
            analyze(path)

    def test_rejects_malformed_metadata_line(self) -> None:
        path = self.make_run([10, 20, 30])
        with self.metadata_path().open("a", encoding="utf-8") as stream:
            stream.write("malformed line without delimiter\n")
        with self.assertRaisesRegex(ValueError, "Malformed metadata line"):
            analyze(path)


if __name__ == "__main__":
    unittest.main()
