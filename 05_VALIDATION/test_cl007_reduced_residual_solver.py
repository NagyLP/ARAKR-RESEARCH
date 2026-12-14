from __future__ import annotations

import random
import unittest
import z3

from cl007_bitvector import evaluate_compress_bv
from cl007_elimination import reconstruct, residual
from cl007_multirc_probe import abc_schedule, compress_r
from cl007_reduced_residual_solver import (
    DEFAULT_KNOWN_STATE,
    build_fixed_target_r3_residual_query,
    symbolic_reconstruct_r3,
)


class TestReducedResidualSolver(unittest.TestCase):
    def test_symbolic_reconstruction_matches_python_elimination(self):
        W = abc_schedule()
        rng = random.Random(20261214)
        for sample in range(24):
            target = tuple(rng.getrandbits(32) for _ in range(8))
            free = tuple(rng.getrandbits(32) for _ in range(3))
            symbols = tuple(
                z3.BitVec(f"r3_reconstruction_{sample}_{i}", 32)
                for i in range(3)
            )
            symbolic = symbolic_reconstruct_r3(target, symbols, W)
            substitution = [
                (symbols[i], z3.BitVecVal(free[i], 32))
                for i in range(3)
            ]
            concrete = tuple(
                z3.simplify(z3.substitute(word, *substitution)).as_long()
                for word in symbolic
            )
            expected = reconstruct(target, free, 3, W)
            self.assertEqual(concrete, expected)

    def test_reduced_residual_is_exact_first_three_output_difference(self):
        W = abc_schedule()
        rng = random.Random(20261215)
        for _ in range(24):
            target = tuple(rng.getrandbits(32) for _ in range(8))
            free = tuple(rng.getrandbits(32) for _ in range(3))
            state = reconstruct(target, free, 3, W)
            output = compress_r(state, W, 3)
            self.assertEqual(output[3:], target[3:])
            self.assertEqual(
                tuple((output[i] - target[i]) & 0xFFFFFFFF for i in range(3)),
                residual(target, free, 3, W),
            )

    def test_fixed_target_has_known_zero_residual(self):
        W = abc_schedule()
        target = compress_r(DEFAULT_KNOWN_STATE, W, 3)
        known_free = DEFAULT_KNOWN_STATE[4:7]
        self.assertEqual(reconstruct(target, known_free, 3, W), DEFAULT_KNOWN_STATE)
        self.assertEqual(residual(target, known_free, 3, W), (0, 0, 0))

    def test_query_declares_only_three_32_bit_variables(self):
        query = build_fixed_target_r3_residual_query(timeout_ms=1000)
        self.assertEqual(len(query.free_words), 3)
        self.assertEqual(sum(word.size() for word in query.free_words), 96)
        self.assertEqual(query.symbolic_bits, 96)
        self.assertEqual(query.known_free_words, DEFAULT_KNOWN_STATE[4:7])
        self.assertTrue(all(z3.is_bv(word) and word.size() == 32 for word in query.free_words))
        self.assertEqual(
            compress_r(query.known_preimage, query.schedule, 3),
            query.target,
        )
        self.assertEqual(
            evaluate_compress_bv(query.known_preimage, query.schedule, 3),
            query.target,
        )

    def test_rejects_bad_timeout(self):
        with self.assertRaises(ValueError):
            build_fixed_target_r3_residual_query(timeout_ms=0)


if __name__ == "__main__":
    unittest.main()
