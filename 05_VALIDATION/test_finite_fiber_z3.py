"""Z3-vs-exhaustive tests for the finite preimage-fiber adapter."""
from itertools import product
import unittest
from unittest.mock import Mock, patch

import z3

from finite_fiber import enumerate_fibers
from finite_fiber_z3 import (
    FiniteIntModel,
    classify_property_with_solver,
    check_global_injectivity,
    compare_fiber_to_exhaustive,
    enumerate_solver_fiber,
)


SUM_MODEL = FiniteIntModel(
    model_id="toy-z3-sum-mod-3-r1",
    variable_domains=((0, 1, 2), (0, 1, 2)),
    output_arity=1,
    forward_python=lambda state: ((state[0] + state[1]) % 3,),
    forward_symbolic=lambda state: ((state[0] + state[1]) % 3,),
)

IDENTITY_MODEL = FiniteIntModel(
    model_id="toy-z3-identity-r1",
    variable_domains=((0, 1, 2), (0, 1, 2)),
    output_arity=2,
    forward_python=lambda state: (state[0], state[1]),
    forward_symbolic=lambda state: (state[0], state[1]),
)


def exhaustive_reference(model):
    full_domain = tuple(product(*model.variable_domains))
    return enumerate_fibers(full_domain, model.python_output)


class FiniteFiberZ3Tests(unittest.TestCase):
    def test_all_complete_sum_fibers_match_exhaustive_oracle(self):
        reference = exhaustive_reference(SUM_MODEL)

        for observation in ((0,), (1,), (2,), (9,)):
            with self.subTest(observation=observation):
                comparison = compare_fiber_to_exhaustive(
                    SUM_MODEL, observation, reference
                )
                self.assertEqual(comparison.status, "MATCH")
                self.assertTrue(comparison.solver_result.complete)
                self.assertEqual(
                    comparison.solver_result.preimages,
                    tuple(sorted(reference.preimages(observation))),
                )
                self.assertEqual(
                    comparison.solver_result.status,
                    "SAT" if reference.preimages(observation) else "UNSAT",
                )
                self.assertEqual(len(comparison.solver_result.formula_sha256), 64)
                self.assertTrue(comparison.solver_result.formula_smt2)
                self.assertTrue(comparison.solver_result.solver_version)

    def test_no_preimage_observation_is_unsat(self):
        result = enumerate_solver_fiber(SUM_MODEL, (9,))
        self.assertEqual(result.status, "UNSAT")
        self.assertTrue(result.complete)
        self.assertEqual(result.preimages, ())

    def test_solver_property_queries_match_exhaustive_property_sets(self):
        reference = exhaustive_reference(SUM_MODEL)
        oracle = reference.analyze(
            (1,),
            {
                "a": lambda state: state[0],
                "b": lambda state: state[1],
                "sum_mod_3": lambda state: (state[0] + state[1]) % 3,
            },
        )

        checks = {
            "a": (
                lambda state: state[0],
                lambda state: state[0],
            ),
            "b": (
                lambda state: state[1],
                lambda state: state[1],
            ),
            "sum_mod_3": (
                lambda state: (state[0] + state[1]) % 3,
                lambda state: (state[0] + state[1]) % 3,
            ),
        }
        for name, (python_property, symbolic_property) in checks.items():
            with self.subTest(property=name):
                result = classify_property_with_solver(
                    SUM_MODEL, (1,), python_property, symbolic_property
                )
                self.assertEqual(result.status, oracle.properties[name].status)
                self.assertEqual(result.feasibility, oracle.feasibility)
                self.assertEqual(len(result.ambiguity_formula_sha256), 64)

                if result.status == "AMBIGUOUS":
                    self.assertIsNotNone(result.witness_pair)
                    left, right = result.witness_pair
                    self.assertNotEqual(python_property(left), python_property(right))
                    self.assertEqual(SUM_MODEL.python_output(left), (1,))
                    self.assertEqual(SUM_MODEL.python_output(right), (1,))
                else:
                    self.assertIsNone(result.witness_pair)

    def test_property_without_preimage_is_inconsistent_not_unique(self):
        result = classify_property_with_solver(
            SUM_MODEL,
            (9,),
            lambda state: state[0],
            lambda state: state[0],
        )
        self.assertEqual(result.status, "INCONSISTENT")
        self.assertEqual(result.feasibility, "UNSAT")
        self.assertIsNone(result.witness_pair)

    def test_global_injectivity_solver_returns_valid_results(self):
        injective = check_global_injectivity(IDENTITY_MODEL)
        self.assertEqual(injective.status, "INJECTIVE")
        self.assertIsNone(injective.witness_pair)

        noninjective = check_global_injectivity(SUM_MODEL)
        self.assertEqual(noninjective.status, "NONINJECTIVE")
        self.assertIsNotNone(noninjective.witness_pair)
        left, right = noninjective.witness_pair
        self.assertNotEqual(left, right)
        self.assertEqual(SUM_MODEL.python_output(left), noninjective.collision_output)
        self.assertEqual(SUM_MODEL.python_output(right), noninjective.collision_output)
        self.assertEqual(len(noninjective.formula_sha256), 64)

    def test_identity_model_fibers_match_full_exhaustive_domain(self):
        reference = exhaustive_reference(IDENTITY_MODEL)
        for observation in product(range(3), repeat=2):
            comparison = compare_fiber_to_exhaustive(
                IDENTITY_MODEL, observation, reference
            )
            self.assertEqual(comparison.status, "MATCH")
            self.assertEqual(comparison.solver_result.preimages, (observation,))

    def test_reference_domain_must_be_the_complete_cartesian_product(self):
        incomplete = enumerate_fibers(((0, 0),), SUM_MODEL.python_output)
        with self.assertRaisesRegex(ValueError, "full Cartesian product"):
            compare_fiber_to_exhaustive(SUM_MODEL, (0,), incomplete)

    def test_unknown_during_enumeration_is_never_promoted_to_unsat(self):
        fake_solver = Mock()
        fake_solver.to_smt2.return_value = "(set-logic QF_LIA)"
        fake_solver.check.return_value = z3.unknown
        fake_solver.reason_unknown.return_value = "timeout"

        with patch("finite_fiber_z3._new_solver", return_value=fake_solver):
            result = enumerate_solver_fiber(SUM_MODEL, (1,))

        self.assertEqual(result.status, "UNKNOWN")
        self.assertFalse(result.complete)
        self.assertEqual(result.reason_unknown, "timeout")

    def test_unknown_feasibility_is_never_promoted_to_unique(self):
        fake_solver = Mock()
        fake_solver.to_smt2.return_value = "(set-logic QF_LIA)"
        fake_solver.check.return_value = z3.unknown
        fake_solver.reason_unknown.return_value = "timeout"

        with patch("finite_fiber_z3._new_solver", return_value=fake_solver):
            result = classify_property_with_solver(
                SUM_MODEL,
                (1,),
                lambda state: state[0],
                lambda state: state[0],
            )

        self.assertEqual(result.status, "UNKNOWN")
        self.assertEqual(result.feasibility, "UNKNOWN")
        self.assertEqual(result.reason_unknown, "timeout")

    def test_timeout_must_be_positive_integer(self):
        with self.assertRaisesRegex(ValueError, "positive integer"):
            enumerate_solver_fiber(SUM_MODEL, (0,), timeout_ms=0)
        with self.assertRaisesRegex(ValueError, "positive integer"):
            enumerate_solver_fiber(SUM_MODEL, (0,), timeout_ms=-1)

    def test_invalid_observation_shape_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "exactly 1 outputs"):
            enumerate_solver_fiber(SUM_MODEL, (0, 1))

    def test_model_rejects_empty_or_duplicate_domains(self):
        with self.assertRaisesRegex(ValueError, "is empty"):
            FiniteIntModel(
                "empty-domain",
                ((),),
                1,
                lambda state: (state[0],),
                lambda state: (state[0],),
            )
        with self.assertRaisesRegex(ValueError, "contains duplicates"):
            FiniteIntModel(
                "duplicate-domain",
                ((0, 0),),
                1,
                lambda state: (state[0],),
                lambda state: (state[0],),
            )


if __name__ == "__main__":
    unittest.main()
