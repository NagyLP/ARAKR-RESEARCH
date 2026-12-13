from __future__ import annotations
import unittest
from cl007_bijectivity_search import run_two_way_fixed_target_search
from cl007_multirc_probe import abc_schedule, COUNTEREXAMPLE_R1

class TestUnifiedBijectivitySearch(unittest.TestCase):
    def test_forward_and_midpoint_queries_agree_on_r1_alternate_preimage(self):
        result = run_two_way_fixed_target_search(
            COUNTEREXAMPLE_R1["H1"], abc_schedule(), rounds=1,
            split_round=0, timeout_ms=10000,
            known_alternate_preimage=COUNTEREXAMPLE_R1["H2"])
        self.assertTrue(result.consistent)
        self.assertEqual(result.classification, "MULTIPLE")
        self.assertEqual(result.direct_result.status, "ALTERNATE_PREIMAGE_FOUND")
        self.assertEqual(result.midpoint_result.status, "ALTERNATE_PREIMAGE_FOUND")
        self.assertEqual(result.direct_result.alternate_preimage, COUNTEREXAMPLE_R1["H2"])
        self.assertEqual(result.midpoint_result.alternate_preimage, COUNTEREXAMPLE_R1["H2"])

    def test_midpoint_split_preserves_same_target_and_rejects_bad_split(self):
        from cl007_bitvector import build_fixed_target_alternate_preimage_query
        from cl007_bidirectional import build_bidirectional_fixed_target_alternate_preimage_query
        source = COUNTEREXAMPLE_R1["H1"]
        direct = build_fixed_target_alternate_preimage_query(source, abc_schedule(), 1, 1000)
        midpoint = build_bidirectional_fixed_target_alternate_preimage_query(source, abc_schedule(), 1, 0, 1000)
        self.assertEqual(direct.target, midpoint.target)
        self.assertEqual(direct.known_preimage, midpoint.known_preimage)
        with self.assertRaises(ValueError):
            build_bidirectional_fixed_target_alternate_preimage_query(source, abc_schedule(), 1, 2, 1000)

if __name__ == "__main__":
    unittest.main()
