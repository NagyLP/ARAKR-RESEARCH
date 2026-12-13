from __future__ import annotations
import unittest
from types import SimpleNamespace
from solver_result import classify_fiber, summarize_fixed_target_result, summarize_global_pair_query

class TestSharedSolverResultContract(unittest.TestCase):
    def test_complete_zero_unique_and_multiple(self):
        self.assertEqual(classify_fiber((0,), (), solver_status="UNSAT", complete=True).classification, "ZERO")
        self.assertEqual(classify_fiber((1,), ((4, 5),), solver_status="UNSAT", complete=True).classification, "UNIQUE")
        self.assertEqual(classify_fiber((2,), ((1,), (2,)), solver_status="UNSAT", complete=True).classification, "MULTIPLE")

    def test_unknown_is_not_zero_or_unique(self):
        for witnesses in ((), ((7, 8),)):
            result = classify_fiber((9,), witnesses, solver_status="UNKNOWN", complete=False, reason_unknown="timeout")
            self.assertEqual(result.classification, "UNKNOWN")
        with self.assertRaises(ValueError):
            classify_fiber((0,), (), solver_status="UNKNOWN", complete=True)

    def test_two_witnesses_prove_multiple_even_if_search_incomplete(self):
        result = classify_fiber((0,), ((1,), (2,)), solver_status="UNKNOWN", complete=False, reason_unknown="timeout")
        self.assertEqual(result.classification, "MULTIPLE")
        self.assertEqual(result.count_lower_bound, 2)

    def test_duplicate_witnesses_do_not_inflate_fiber_count(self):
        result = classify_fiber((0,), ((1,), (1,)), solver_status="UNKNOWN", complete=False)
        self.assertEqual(result.classification, "UNKNOWN")
        self.assertEqual(result.count_lower_bound, 1)

    def test_fixed_target_adapters(self):
        result = SimpleNamespace(status="ALTERNATE_PREIMAGE_FOUND", known_preimage=(0,) * 8,
            alternate_preimage=(1,) * 8, target=(3,) * 8, rounds=3, formula_sha256="abc", reason_unknown=None)
        self.assertEqual(summarize_fixed_target_result(result).classification, "MULTIPLE")
        result.status = "NO_ALTERNATE_PREIMAGE_FOR_TARGET"
        result.alternate_preimage = None
        self.assertEqual(summarize_fixed_target_result(result).classification, "UNIQUE")
        result.status = "UNKNOWN"
        result.reason_unknown = "timeout"
        self.assertEqual(summarize_fixed_target_result(result).classification, "UNKNOWN")

    def test_global_bijectivity_requires_complete_domain(self):
        result = SimpleNamespace(status="INJECTIVE_FOR_FIXED_SCHEDULE", complete_domain_query=True,
            rounds=64, formula_sha256="abc", reason_unknown=None)
        self.assertEqual(summarize_global_pair_query(result).classification, "BIJECTIVE")
        result.complete_domain_query = False
        self.assertEqual(summarize_global_pair_query(result).classification, "UNKNOWN")

    def test_global_collision_witness(self):
        result = SimpleNamespace(status="COLLISION_FOUND", complete_domain_query=True, rounds=2,
            left_state=(0,), right_state=(1,), common_output=(7,), formula_sha256="abc", reason_unknown=None)
        summary = summarize_global_pair_query(result)
        self.assertEqual(summary.classification, "NON_BIJECTIVE")
        self.assertEqual(summary.witness_pair, ((0,), (1,)))

if __name__ == "__main__":
    unittest.main()
