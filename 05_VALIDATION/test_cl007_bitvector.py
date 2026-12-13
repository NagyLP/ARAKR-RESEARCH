"""Exact bit-vector/Python equivalence tests for the CL-007 forward model."""
import hashlib
import random
import unittest
from unittest.mock import Mock

import z3

import cl007_multirc_probe as python_ref
from cl007_bitvector import (
    FixedTargetAlternatePreimageQuery,
    build_fixed_target_alternate_preimage_query,
    compress_bv,
    evaluate_compress_bv,
    solve_fixed_target_alternate_preimage,
    verify_collision_pair,
    verify_forward_equivalence,
)


SEED = 20261213


class CL007BitVectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schedule = python_ref.abc_schedule()

    def test_bitvector_forward_matches_python_for_r1_r2_r3_r64(self):
        rng = random.Random(SEED)
        for rounds in (1, 2, 3, 64):
            for sample in range(12):
                state = tuple(rng.getrandbits(32) for _ in range(8))
                with self.subTest(rounds=rounds, sample=sample):
                    expected = python_ref.compress_r(state, self.schedule, rounds)
                    actual = evaluate_compress_bv(state, self.schedule, rounds)
                    self.assertEqual(actual, expected)
                    self.assertEqual(
                        verify_forward_equivalence(state, self.schedule, rounds),
                        expected,
                    )

    def test_known_r1_collision_pair_matches_bitvector(self):
        ce = python_ref.COUNTEREXAMPLE_R1
        output = verify_collision_pair(
            ce["H1"], ce["H2"], self.schedule, rounds=1
        )
        self.assertEqual(output, ce["C"])

    def test_known_r2_collision_pair_matches_bitvector(self):
        ce = python_ref.COUNTEREXAMPLE_R2
        output = verify_collision_pair(
            ce["H1"], ce["H2"], self.schedule, rounds=2
        )
        self.assertEqual(output, ce["C"])

    def test_fixed_target_query_accepts_known_r1_alternate_preimage(self):
        ce = python_ref.COUNTEREXAMPLE_R1
        query = build_fixed_target_alternate_preimage_query(
            ce["H1"], self.schedule, rounds=1, timeout_ms=10000
        )
        self.assertEqual(query.target, ce["C"])
        query.solver.add(
            *[
                query.candidate[i] == z3.BitVecVal(ce["H2"][i], 32)
                for i in range(8)
            ]
        )
        result = solve_fixed_target_alternate_preimage(query)
        self.assertEqual(result.status, "ALTERNATE_PREIMAGE_FOUND")
        self.assertEqual(result.alternate_preimage, ce["H2"])
        self.assertEqual(result.target, ce["C"])
        self.assertEqual(len(result.formula_sha256), 64)
        self.assertEqual(
            result.formula_sha256,
            hashlib.sha256(query.solver.to_smt2().encode("utf-8")).hexdigest(),
        )

    def test_fixed_target_query_accepts_known_r2_alternate_preimage(self):
        ce = python_ref.COUNTEREXAMPLE_R2
        query = build_fixed_target_alternate_preimage_query(
            ce["H1"], self.schedule, rounds=2, timeout_ms=10000
        )
        self.assertEqual(query.target, ce["C"])
        query.solver.add(
            *[
                query.candidate[i] == z3.BitVecVal(ce["H2"][i], 32)
                for i in range(8)
            ]
        )
        result = solve_fixed_target_alternate_preimage(query)
        self.assertEqual(result.status, "ALTERNATE_PREIMAGE_FOUND")
        self.assertEqual(result.alternate_preimage, ce["H2"])
        self.assertEqual(result.target, ce["C"])

    def test_fixed_target_query_rejects_wrong_state_arity(self):
        with self.assertRaisesRegex(ValueError, "exactly eight words"):
            build_fixed_target_alternate_preimage_query(
                (1, 2, 3), self.schedule, rounds=1
            )

    def test_solver_unknown_is_preserved(self):
        fake_solver = Mock()
        fake_solver.to_smt2.return_value = "(check-sat)"
        fake_solver.check.return_value = z3.unknown
        fake_solver.reason_unknown.return_value = "timeout"
        query = FixedTargetAlternatePreimageQuery(
            rounds=1,
            schedule=tuple(self.schedule),
            known_preimage=(0,) * 8,
            target=(0,) * 8,
            candidate=tuple(z3.BitVec("unknown_x_%d" % i, 32) for i in range(8)),
            solver=fake_solver,
            formula_smt2="(check-sat)",
            formula_sha256="0" * 64,
            solver_version="test-version",
        )
        result = solve_fixed_target_alternate_preimage(query)
        self.assertEqual(result.status, "UNKNOWN")
        self.assertEqual(result.reason_unknown, "timeout")
        self.assertIsNone(result.alternate_preimage)

    def test_round_count_and_expression_width_are_validated(self):
        with self.assertRaisesRegex(ValueError, r"\[1, 64\]"):
            compress_bv(tuple(z3.BitVec("bad_r_%d" % i, 32) for i in range(8)),
                        self.schedule, 0)
        with self.assertRaisesRegex(TypeError, "32-bit bit-vector"):
            compress_bv(
                (z3.BitVec("wide_x", 64),) +
                tuple(z3.BitVec("normal_%d" % i, 32) for i in range(7)),
                self.schedule, 1
            )

    def test_schedule_must_contain_required_round_words(self):
        with self.assertRaisesRegex(ValueError, "at least 3 words"):
            evaluate_compress_bv((0,) * 8, (1, 2), rounds=3)


if __name__ == "__main__":
    unittest.main()
