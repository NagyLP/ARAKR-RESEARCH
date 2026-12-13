from __future__ import annotations

import hashlib
import unittest

import z3

from cl007_global_injectivity import (
    GlobalTwoStateInjectivityQuery,
    build_global_two_state_injectivity_query,
    solve_global_two_state_injectivity_query,
)
from cl007_multirc_probe import (
    COUNTEREXAMPLE_R2,
    MASK,
    abc_schedule,
)


class TestGlobalTwoStateInjectivityModel(unittest.TestCase):
    def setUp(self):
        self.schedule = abc_schedule()

    def test_complete_pair_formula_accepts_known_r2_pair_when_pinned(self):
        # This is a formula/witness acceptance test, not a 64-round result
        # and not an unconstrained discovery experiment.
        left = COUNTEREXAMPLE_R2["H1"]
        right = COUNTEREXAMPLE_R2["H2"]
        delta = tuple((right[i] - left[i]) & MASK for i in range(8))

        query = build_global_two_state_injectivity_query(
            self.schedule, rounds=2, timeout_ms=10000
        )
        query.solver.add(*[
            query.state[i] == z3.BitVecVal(left[i], 32)
            for i in range(8)
        ])
        query.solver.add(*[
            query.delta[i] == z3.BitVecVal(delta[i], 32)
            for i in range(8)
        ])

        result = solve_global_two_state_injectivity_query(query)
        self.assertEqual(result.status, "COLLISION_FOUND")
        self.assertEqual(result.left_state, left)
        self.assertEqual(result.right_state, right)
        self.assertEqual(result.delta, delta)
        self.assertEqual(result.common_output, COUNTEREXAMPLE_R2["C"])
        self.assertFalse(result.complete_domain_query)
        self.assertEqual(
            result.formula_sha256,
            hashlib.sha256(result.formula_smt2.encode("utf-8")).hexdigest(),
        )

    def test_zero_difference_is_excluded(self):
        query = build_global_two_state_injectivity_query(
            self.schedule, rounds=1, timeout_ms=10000
        )
        query.solver.push()
        query.solver.add(*[
            word == z3.BitVecVal(0, 32)
            for word in query.delta
        ])
        self.assertEqual(query.solver.check(), z3.unsat)
        query.solver.pop()

    def test_unknown_is_preserved(self):
        class UnknownSolver:
            def to_smt2(self):
                return "(check-sat)"

            def check(self):
                return z3.unknown

            def reason_unknown(self):
                return "timeout"

            def assertions(self):
                return ()

        fake_solver = UnknownSolver()
        query = GlobalTwoStateInjectivityQuery(
            rounds=64,
            schedule=tuple(self.schedule),
            state=tuple(z3.BitVec("unknown_h_%d" % i, 32) for i in range(8)),
            delta=tuple(z3.BitVec("unknown_d_%d" % i, 32) for i in range(8)),
            solver=fake_solver,
            base_assertions=(),
            timeout_ms=60000,
            solver_version="test-version",
        )
        result = solve_global_two_state_injectivity_query(query)
        self.assertEqual(result.status, "UNKNOWN")
        self.assertEqual(result.reason_unknown, "timeout")
        self.assertIsNone(result.left_state)
        self.assertIsNone(result.right_state)
        self.assertTrue(result.complete_domain_query)

    def test_unsat_on_modified_query_is_not_promoted_to_global_injectivity(self):
        query = build_global_two_state_injectivity_query(
            self.schedule, rounds=1, timeout_ms=10000
        )
        query.solver.add(z3.BoolVal(False))
        result = solve_global_two_state_injectivity_query(query)
        self.assertEqual(result.status, "UNSAT_FOR_MODIFIED_QUERY")
        self.assertFalse(result.complete_domain_query)

    def test_builder_rejects_bad_rounds_schedule_and_timeout(self):
        with self.assertRaisesRegex(ValueError, r"\[1, 64\]"):
            build_global_two_state_injectivity_query(
                self.schedule, rounds=0, timeout_ms=1000
            )
        with self.assertRaisesRegex(ValueError, "at least 64 words"):
            build_global_two_state_injectivity_query(
                self.schedule[:10], rounds=64, timeout_ms=1000
            )
        with self.assertRaisesRegex(ValueError, "positive integer"):
            build_global_two_state_injectivity_query(
                self.schedule, rounds=64, timeout_ms=0
            )


if __name__ == "__main__":
    unittest.main()
