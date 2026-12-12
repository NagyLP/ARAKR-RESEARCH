"""Full-output validation for the CL-007 r=1,2,3 elimination cascade.

ID: ARAKR-CL007-ELIMINATION-VERIFICATION-R1

These tests validate reconstruction of a known preimage and the reduced
residual-map identities. They do NOT search for a second preimage and do NOT
claim a three-round collision or non-injectivity.
"""
import random
import unittest

import cl007_multirc_probe as p
from cl007_elimination import (
    audit_reconstruction,
    reconstruct,
    residual,
    verify_candidate,
)


SAMPLES = 200
SEED = 20261210
WORD_MODULUS = 1 << 32


class CL007EliminationVerification(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.W = p.abc_schedule()
        rng = random.Random(SEED)
        cls.states = [
            tuple(rng.getrandbits(32) for _ in range(8))
            for _ in range(SAMPLES)
        ]

    def assert_full_reconstruction(self, H, rounds):
        C = p.compress_r(H, self.W, rounds)
        free_words = H[4:4 + rounds]

        candidate = reconstruct(C, free_words, rounds, self.W)
        self.assertEqual(candidate, H)

        is_exact, checked = verify_candidate(C, free_words, rounds, self.W)
        self.assertTrue(is_exact)
        self.assertEqual(checked, H)

        # Verify the full eight-word output, not merely the r-word residual.
        C_check = p.compress_r(checked, self.W, rounds)
        self.assertEqual(C_check, C)
        for i in range(8):
            self.assertEqual(C_check[i], C[i])

        self.assertEqual(residual(C, free_words, rounds, self.W), (0,) * rounds)

    def test_round1_random_states(self):
        for H in self.states:
            self.assert_full_reconstruction(H, 1)

    def test_round2_random_states(self):
        for H in self.states:
            self.assert_full_reconstruction(H, 2)

    def test_round3_random_states(self):
        for H in self.states:
            self.assert_full_reconstruction(H, 3)

    def test_edge_states(self):
        states = [
            (0,) * 8,
            (p.MASK,) * 8,
            (0xAAAAAAAA,) * 8,
            (0x55555555,) * 8,
            tuple(1 << i for i in range(8)),
            tuple(p.MASK ^ (1 << i) for i in range(8)),
        ]
        for H in states:
            for rounds in (1, 2, 3):
                with self.subTest(state=H, rounds=rounds):
                    self.assert_full_reconstruction(H, rounds)

    def test_arbitrary_target_eliminated_tail_equations(self):
        """For arbitrary C/free words, outputs r..7 are satisfied by construction."""
        rng = random.Random(SEED + 1)
        for rounds in (1, 2, 3):
            for _ in range(SAMPLES):
                C = tuple(rng.getrandbits(32) for _ in range(8))
                free_words = tuple(
                    rng.getrandbits(32) for _ in range(rounds)
                )
                H = reconstruct(C, free_words, rounds, self.W)
                actual = p.compress_r(H, self.W, rounds)
                self.assertEqual(actual[rounds:], C[rounds:])

    def test_residual_is_exact_first_r_output_difference(self):
        rng = random.Random(SEED + 2)
        for rounds in (1, 2, 3):
            for _ in range(SAMPLES):
                C = tuple(rng.getrandbits(32) for _ in range(8))
                free_words = tuple(
                    rng.getrandbits(32) for _ in range(rounds)
                )
                H = reconstruct(C, free_words, rounds, self.W)
                actual = p.compress_r(H, self.W, rounds)
                expected = tuple(
                    (actual[i] - C[i]) & p.MASK
                    for i in range(rounds)
                )
                self.assertEqual(
                    residual(C, free_words, rounds, self.W),
                    expected,
                )
                is_exact, checked = verify_candidate(
                    C, free_words, rounds, self.W
                )
                self.assertEqual(is_exact, actual == C)
                self.assertEqual(checked, H)
                self.assertEqual(
                    is_exact,
                    residual(C, free_words, rounds, self.W) == (0,) * rounds,
                )

    def test_modulo_2_32_input_normalization(self):
        rng = random.Random(SEED + 3)
        for rounds in (1, 2, 3):
            C = tuple(rng.getrandbits(32) for _ in range(8))
            free_words = tuple(
                rng.getrandbits(32) for _ in range(rounds)
            )
            C_lifted = tuple(x + WORD_MODULUS for x in C)
            free_lifted = tuple(x + WORD_MODULUS for x in free_words)

            self.assertEqual(
                reconstruct(C, free_words, rounds, self.W),
                reconstruct(C_lifted, free_lifted, rounds, self.W),
            )
            self.assertEqual(
                residual(C, free_words, rounds, self.W),
                residual(C_lifted, free_lifted, rounds, self.W),
            )
            self.assertEqual(
                verify_candidate(C, free_words, rounds, self.W)[0],
                verify_candidate(C_lifted, free_lifted, rounds, self.W)[0],
            )

    def test_forward_inverse_roundtrip_through_64_rounds(self):
        rng = random.Random(SEED + 4)
        for rounds in (1, 2, 3, 4, 8, 64):
            for _ in range(100):
                H = tuple(rng.getrandbits(32) for _ in range(8))
                P = p.forward_r(H, self.W, rounds)
                self.assertEqual(p.inverse_r(P, self.W, rounds), H)

                Q = p.inverse_r(H, self.W, rounds)
                self.assertEqual(p.forward_r(Q, self.W, rounds), H)

    def test_schedule_iterator_is_consumed_once(self):
        for rounds in (1, 2, 3):
            H = self.states[rounds]
            C = p.compress_r(H, self.W, rounds)
            free_words = H[4:4 + rounds]

            candidate = reconstruct(C, free_words, rounds, iter(self.W))
            self.assertEqual(candidate, H)

            residual_value = residual(C, free_words, rounds, iter(self.W))
            self.assertEqual(residual_value, (0,) * rounds)

            is_exact, checked = verify_candidate(
                C, free_words, rounds, iter(self.W)
            )
            self.assertTrue(is_exact)
            self.assertEqual(checked, H)

    def test_reconstruction_rejects_unsupported_depth_and_bad_lengths(self):
        C = (0,) * 8
        with self.assertRaises(ValueError):
            reconstruct(C, (), 4, self.W)
        with self.assertRaises(ValueError):
            reconstruct(C[:7], (0,), 1, self.W)
        with self.assertRaises(ValueError):
            reconstruct(C, (), 1, self.W)
        with self.assertRaises(ValueError):
            reconstruct(C, (0,), 3, self.W)
        with self.assertRaises(ValueError):
            reconstruct(C, (0,), 1, self.W[:0])

    def test_audit_reconstruction_200_samples(self):
        result = audit_reconstruction(samples=SAMPLES, seed=SEED)
        for rounds in (1, 2, 3):
            with self.subTest(rounds=rounds):
                self.assertEqual(
                    result[rounds]["reconstructed"], SAMPLES
                )
                self.assertEqual(
                    result[rounds]["tail_constraints"], SAMPLES
                )
                self.assertEqual(
                    result[rounds]["residual_checks"], 2 * SAMPLES
                )
                self.assertEqual(result[rounds]["status"], "PASS")

    def test_empty_sample_audit_is_rejected(self):
        with self.assertRaises(ValueError):
            audit_reconstruction(samples=0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
