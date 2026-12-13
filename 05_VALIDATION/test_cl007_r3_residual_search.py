from __future__ import annotations
import unittest
import z3
from cl007_elimination import reconstruct, residual
from cl007_multirc_probe import abc_schedule, compress_r
from cl007_r3_residual_search import build_r3_alternate_preimage_query, reconstruct_r3_state_bv, reduced_residual_bv

def _eval_bv(words):
    result = []
    for word in words:
        simplified = z3.simplify(word)
        if not z3.is_bv_value(simplified):
            raise AssertionError("expression did not simplify to a concrete bit-vector")
        result.append(simplified.as_long())
    return tuple(result)

class TestR3ReducedResidualModel(unittest.TestCase):
    def setUp(self):
        self.schedule = abc_schedule()

    def test_symbolic_reconstruction_matches_python_reconstruction(self):
        known = (0x12345678, 0x9ABCDEF0, 1, 2, 3, 4, 5, 6)
        target = compress_r(known, self.schedule, 3)
        free = known[4:7]
        symbolic = tuple(z3.BitVecVal(word, 32) for word in free)
        reconstructed = _eval_bv(reconstruct_r3_state_bv(target, symbolic, self.schedule))
        self.assertEqual(reconstructed, reconstruct(target, free, 3, self.schedule))
        self.assertEqual(reconstructed, known)

    def test_symbolic_residual_matches_python_reduced_residual(self):
        known = (0x12345678, 0x9ABCDEF0, 1, 2, 3, 4, 5, 6)
        target = compress_r(known, self.schedule, 3)
        free = known[4:7]
        symbolic = tuple(z3.BitVecVal(word, 32) for word in free)
        self.assertEqual(_eval_bv(reduced_residual_bv(target, symbolic, self.schedule)),
                         residual(target, free, 3, self.schedule))

    def test_zero_residual_reconstructs_all_eight_output_words(self):
        known = (0,) * 8
        target = compress_r(known, self.schedule, 3)
        self.assertEqual(residual(target, known[4:7], 3, self.schedule), (0, 0, 0))
        candidate = reconstruct(target, known[4:7], 3, self.schedule)
        self.assertEqual(compress_r(candidate, self.schedule, 3), target)

    def test_query_is_96_symbolic_bits_and_excludes_known_root(self):
        query = build_r3_alternate_preimage_query((0,) * 8, self.schedule, timeout_ms=1000)
        self.assertEqual(len(query.candidate_free_words), 3)
        self.assertTrue(all(word.size() == 32 for word in query.candidate_free_words))
        self.assertEqual(query.known_free_words, (0, 0, 0))
        self.assertIn("cl007_r3_fiber", query.formula_smt2)
        self.assertEqual(len(query.formula_sha256), 64)

    def test_invalid_timeout_and_state_rejected(self):
        with self.assertRaises(ValueError):
            build_r3_alternate_preimage_query((0,) * 8, self.schedule, timeout_ms=0)
        with self.assertRaises(ValueError):
            build_r3_alternate_preimage_query((0,) * 7, self.schedule, timeout_ms=1000)

if __name__ == "__main__":
    unittest.main()
