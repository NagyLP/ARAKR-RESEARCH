import hashlib
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from sha02_round_trace import EXPECTED_TRACE_BYTES, EXPECTED_TRACE_SHA256, canonical_jsonl, trace_genesis

class SHA02RoundTraceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = trace_genesis()
        cls.rows = cls.result["records"]

    def test_exactly_192_round_records(self):
        self.assertEqual(len(self.rows), 192)

    def test_three_blocks_have_64_ordered_rounds(self):
        groups = [self.rows[:64], self.rows[64:128], self.rows[128:]]
        self.assertEqual([(g[0]["hash_stage"],g[0]["block_index"]) for g in groups],
                         [("sha256_first",0),("sha256_first",1),("sha256_second",0)])
        for group in groups:
            self.assertEqual([r["round_index"] for r in group],list(range(64)))

    def test_round_state_continuity_within_blocks(self):
        for start in (0,64,128):
            group=self.rows[start:start+64]
            for previous,current in zip(group,group[1:]):
                self.assertEqual(previous["state_after"],current["state_before"])

    def test_each_block_starts_from_the_correct_chaining_state(self):
        self.assertEqual(
            self.rows[0]["state_before"],
            "6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19",
        )
        self.assertEqual(
            self.rows[64]["state_before"],
            "bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b",
        )
        self.assertEqual(
            self.rows[128]["state_before"],
            "6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19",
        )

    def test_checkpoints_match_reference_and_hashlib(self):
        self.assertEqual(self.result["c1"].hex(),"bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b")
        self.assertEqual(self.result["c2"].hex(),"af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d")
        self.assertEqual(self.result["c3"].hex(),"6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000")
        self.assertEqual(self.result["display"],"000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f")
        self.assertEqual(hashlib.sha256(self.result["header"]).digest(),self.result["c2"])
        self.assertEqual(hashlib.sha256(self.result["c2"]).digest(),self.result["c3"])

    def test_padding_blocks_and_message_lengths(self):
        self.assertEqual([len(x) for x in self.result["blocks"]],[64,64,64])
        self.assertEqual(self.result["blocks"][1][-8:].hex(),"0000000000000280")
        self.assertEqual(self.result["blocks"][2][-8:].hex(),"0000000000000100")

    def test_canonical_jsonl_size_and_checksum(self):
        payload=canonical_jsonl(self.rows)
        self.assertEqual(len(payload),EXPECTED_TRACE_BYTES)
        self.assertEqual(hashlib.sha256(payload).hexdigest(),EXPECTED_TRACE_SHA256)

    def test_archived_trace_matches_regenerated_trace(self):
        root=Path(__file__).resolve().parents[1]
        archive=root/"07_ARCHIVE"/"SHA02_192_ROUND_TRACE_2026-12-05.jsonl"
        self.assertTrue(archive.is_file(),f"Missing trace archive: {archive}")
        self.assertEqual(archive.read_bytes(),self.result["payload"])

    def test_cli_regenerates_identical_archive(self):
        root=Path(__file__).resolve().parents[1]
        script=root/"04_IMPLEMENTATIONS"/"Python"/"sha02_round_trace.py"
        with tempfile.TemporaryDirectory() as temp_dir:
            output=Path(temp_dir)/"regenerated.jsonl"
            env=os.environ.copy()
            env["PYTHONPATH"]=str(root/"04_IMPLEMENTATIONS"/"Python")
            completed=subprocess.run(
                [sys.executable,str(script),"--output",str(output)],
                cwd=root,env=env,capture_output=True,text=True,check=True
            )
            self.assertEqual(output.read_bytes(),self.result["payload"])
            self.assertIn("round_records=192",completed.stdout)
            self.assertIn(EXPECTED_TRACE_SHA256,completed.stdout)

if __name__=="__main__":
    unittest.main(verbosity=2)
