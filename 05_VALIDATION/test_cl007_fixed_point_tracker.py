from __future__ import annotations
import unittest
from cl007_fixed_point_tracker import build_fixed_point_alternate_preimage_query, compare_fixed_points, compute_fixed_point, track_round_depths
from cl007_multirc_probe import abc_schedule

class TestFixedPointTracker(unittest.TestCase):
    def setUp(self):
        self.schedule = abc_schedule()

    def test_every_round_depth_zero_through_64_is_verified(self):
        records = track_round_depths(self.schedule)
        self.assertEqual(len(records), 65)
        self.assertEqual(tuple(item.rounds for item in records), tuple(range(65)))
        for item in records:
            self.assertTrue(item.verified)
            self.assertEqual(item.working_state, (0,) * 8)
            self.assertEqual(item.compression_output, item.state)

    def test_64_round_construction_is_forward_verified(self):
        point = compute_fixed_point(self.schedule, 64)
        self.assertTrue(point.verified)
        self.assertEqual(point.working_state, (0,) * 8)

    def test_schedule_comparison_has_exact_modular_and_xor_deltas(self):
        perturbed = list(self.schedule)
        perturbed[0] ^= 1
        result = compare_fixed_points(self.schedule, perturbed, 3)
        expected = tuple((result.right_state[i] - result.left_state[i]) & 0xFFFFFFFF for i in range(8))
        self.assertEqual(result.modular_delta, expected)
        self.assertEqual(result.xor_delta, tuple(result.right_state[i] ^ result.left_state[i] for i in range(8)))

    def test_invalid_depths_are_rejected(self):
        with self.assertRaises(ValueError):
            compute_fixed_point(self.schedule, 65)
        with self.assertRaises(ValueError):
            track_round_depths(self.schedule, (1, 1))

    def test_fixed_point_fiber_query_targets_fixed_point_output(self):
        query = build_fixed_point_alternate_preimage_query(self.schedule, 2, timeout_ms=1000)
        self.assertEqual(query.target, query.known_preimage)
        self.assertEqual(query.rounds, 2)
        self.assertEqual(len(query.candidate), 8)

if __name__ == "__main__":
    unittest.main()
