"""Regression tests for the CL-007 multi-round structural theorems T1-T5.

ID: ARAKR-CL007-MULTIRC-R1
unittest style on purpose: the existing `unittest discover` CI step executes this
module without any workflow change.
"""
import random
import unittest

import cl007_multirc_probe as p

SAMPLES = 120
SEED = 20261210


class TestCL007MultiRound(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.W = p.abc_schedule()
        rnd = random.Random(SEED)
        cls.states = [tuple(rnd.getrandbits(32) for _ in range(8)) for _ in range(SAMPLES)]

    def test_real_abc_schedule_words(self):
        self.assertEqual(self.W[0], 0x61626380)
        self.assertEqual(self.W[1], 0x00000000)
        self.assertEqual(self.W[15], 0x00000018)
        self.assertEqual(len(self.W), 64)

    def test_round_inverse_both_identities(self):
        for H in self.states[:40]:
            for r in (1, 2, 3, 4):
                self.assertEqual(p.inverse_r(p.forward_r(H, self.W, r), self.W, r), H)
                self.assertEqual(p.forward_r(p.inverse_r(H, self.W, r), self.W, r), H)

    def test_T1_count_matches_closed_formula(self):
        for r in range(1, 13):
            self.assertEqual(len(p.linear_positions(r)), p.shift_linear_count(r))
            self.assertEqual(p.shift_linear_count(r), 2 * max(0, 4 - r))

    def test_T1_positions_by_depth(self):
        self.assertEqual(p.linear_positions(1), (2, 3, 4, 6, 7, 8))
        self.assertEqual(p.linear_positions(2), (3, 4, 7, 8))
        self.assertEqual(p.linear_positions(3), (4, 8))
        for r in range(4, 9):
            self.assertEqual(p.linear_positions(r), ())

    def test_T1_affine_relation_holds_on_samples(self):
        for r in range(1, 5):
            for m in p.linear_positions(r):
                j = p.linear_partner(m, r)
                for H in self.states:
                    self.assertEqual(p.compress_r(H, self.W, r)[m - 1],
                                     (H[m - 1] + H[j]) & p.MASK)

    def test_T2_elim1_exact(self):
        for H in self.states:
            self.assertEqual(p.elim1(p.compress_r(H, self.W, 1), H[4], self.W), H)

    def test_T2_elim2_exact(self):
        for H in self.states:
            self.assertEqual(p.elim2(p.compress_r(H, self.W, 2), H[4], H[5], self.W), H)

    def test_T2_elim3_exact(self):
        for H in self.states:
            self.assertEqual(p.elim3(p.compress_r(H, self.W, 3), H[4], H[5], H[6], self.W), H)

    def test_T2_residual_dimensions(self):
        self.assertEqual([p.residual_bits(r) for r in (1, 2, 3)], [32, 64, 96])
        for r in range(4, 9):
            self.assertEqual(p.residual_bits(r), 256)

    def test_T3_additive_subgroup_cardinality_bits(self):
        expected = [64, 128, 192, 256, 256]
        self.assertEqual(
            [p.delta_subgroup_cardinality_bits(r) for r in (1, 2, 3, 4, 5)],
            expected,
        )
        # Backward-compatible function name; this is log2 cardinality,
        # not a vector-space dimension.
        self.assertEqual(
            [p.delta_subspace_bits(r) for r in (1, 2, 3, 4, 5)],
            expected,
        )

    def test_T3_delta_pattern_r1(self):
        ce = p.COUNTEREXAMPLE_R1
        d = [(x - y) & p.MASK for x, y in zip(ce["H1"], ce["H2"])]
        for i in (0, 2, 4, 6):
            self.assertEqual((d[i] + d[i + 1]) & p.MASK, 0)

    def test_T3_delta_pattern_r2(self):
        ce = p.COUNTEREXAMPLE_R2
        d = [(x - y) & p.MASK for x, y in zip(ce["H1"], ce["H2"])]
        for i, j in ((0, 2), (1, 3), (4, 6), (5, 7)):
            self.assertEqual((d[i] + d[j]) & p.MASK, 0)

    def test_T4_unique_fixed_point_all_depths(self):
        for r in (1, 2, 3, 4, 8, 64):
            Hs = p.fixed_point(self.W, r)
            self.assertEqual(p.forward_r(Hs, self.W, r), (0,) * 8)
            self.assertEqual(p.compress_r(Hs, self.W, r), Hs)

    def test_T5_r4_coefficient_two_barrier(self):
        for H in self.states:
            self.assertEqual(p.r4_barrier(H, self.W), (True, True))

    def test_counterexample_r1_verifies(self):
        self.assertTrue(p.verify_counterexample(p.COUNTEREXAMPLE_R1, self.W))

    def test_counterexample_r2_verifies(self):
        self.assertTrue(p.verify_counterexample(p.COUNTEREXAMPLE_R2, self.W))

    def test_r2_wrong_word_is_rejected(self):
        ce = dict(p.COUNTEREXAMPLE_R2)
        bad = list(ce["H1"]); bad[3] = 0xAAFC395C
        ce["H1"] = tuple(bad)
        self.assertFalse(p.verify_counterexample(ce, self.W))

    def test_counterexample_states_differ(self):
        for ce in (p.COUNTEREXAMPLE_R1, p.COUNTEREXAMPLE_R2):
            self.assertNotEqual(ce["H1"], ce["H2"])

    def test_audit_helper_reports_full_agreement(self):
        res = p.audit(samples=24, seed=SEED)
        self.assertTrue(all(v[1] for v in res["T1"].values()))
        self.assertTrue(all(n == 24 for n in res["T2"].values()))
        self.assertTrue(all(res["T4"].values()))
        self.assertEqual(res["T5"], (24, 24))
        self.assertTrue(all(res["counterexamples"].values()))


if __name__ == "__main__":
    unittest.main(verbosity=2)

