import json
import tempfile
import unittest
from pathlib import Path

from sha02_isr01_trace import TraceValidationError, generate_isr01_run, validate_isr01_run


class ISR01TraceFormatTests(unittest.TestCase):
    def test_generated_bundle_has_three_compressions_and_192_records(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            manifest = generate_isr01_run(root, source_revision="test-revision")
            self.assertEqual(manifest["schema_version"], "ISR01-1.0")
            self.assertTrue(validate_isr01_run(root))
            for index in range(1, 4):
                records = (root / f"compression_{index:02d}.jsonl").read_text().splitlines()
                self.assertEqual(len(records), 64)
                schedule = json.loads((root / f"schedule_{index:02d}.json").read_text())
                self.assertEqual(schedule["word_count"], 64)
                self.assertEqual(len(schedule["words"]), 64)

    def test_round_records_use_eight_words_per_state(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            generate_isr01_run(root, source_revision="test-revision")
            first = json.loads((root / "compression_01.jsonl").read_text().splitlines()[0])
            self.assertEqual(len(first["state_before"]), 8)
            self.assertEqual(len(first["state_after"]), 8)
            self.assertTrue(all(len(word) == 8 for word in first["state_before"]))
            self.assertTrue(all(len(word) == 8 for word in first["state_after"]))

    def test_integrity_tampering_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            generate_isr01_run(root, source_revision="test-revision")
            path = root / "compression_01.jsonl"
            path.write_bytes(path.read_bytes() + b" ")
            with self.assertRaisesRegex(TraceValidationError, "file_size|file_checksum"):
                validate_isr01_run(root)

    def test_trace_distinguishes_s64_from_feed_forward_output(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            generate_isr01_run(root, source_revision="test-revision")
            doc = json.loads((root / "compression_summaries.json").read_text())
            first = doc["compressions"][0]
            self.assertEqual(first["trace_record_count"], 64)
            self.assertEqual(first["input_block_length"], 64)
            self.assertNotEqual(first["final_working_state"], first["feed_forward_output"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
