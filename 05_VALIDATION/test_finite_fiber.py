"""Tests for the exact exhaustive finite-fiber reference backend."""
import unittest

from finite_fiber import enumerate_fibers


class FiniteFiberTests(unittest.TestCase):
    def test_complete_fibers_are_exact_for_z3_sum_map(self):
        domain = tuple((a, b) for a in range(3) for b in range(3))
        index = enumerate_fibers(domain, lambda state: (state[0] + state[1]) % 3)

        self.assertEqual(len(index.domain), 9)
        self.assertEqual(set(index.fibers), {0, 1, 2})
        self.assertEqual([len(index.preimages(y)) for y in range(3)], [3, 3, 3])
        for y in range(3):
            self.assertEqual(
                set(index.preimages(y)),
                {(a, b) for a in range(3) for b in range(3) if (a + b) % 3 == y},
            )

    def test_coordinates_ambiguous_but_derived_sum_unique(self):
        domain = tuple((a, b) for a in range(3) for b in range(3))
        index = enumerate_fibers(domain, lambda state: (state[0] + state[1]) % 3)
        properties = {
            "a": lambda state: state[0],
            "b": lambda state: state[1],
            "sum_mod_3": lambda state: (state[0] + state[1]) % 3,
        }

        report = index.analyze(1, properties)
        self.assertEqual(report.feasibility, "SAT")
        self.assertEqual(report.whole_state_status, "AMBIGUOUS")
        self.assertEqual(report.properties["a"].status, "AMBIGUOUS")
        self.assertEqual(report.properties["b"].status, "AMBIGUOUS")
        self.assertEqual(report.properties["sum_mod_3"].status, "UNIQUE")
        self.assertEqual(report.properties["sum_mod_3"].values, (1,))

        for name in ("a", "b"):
            witness = report.properties[name].witness_pair
            self.assertIsNotNone(witness)
            self.assertNotEqual(
                properties[name](witness[0]), properties[name](witness[1])
            )
            self.assertEqual(sum(witness[0]) % 3, sum(witness[1]) % 3)

    def test_injective_map_and_unique_state(self):
        domain = tuple(range(5))
        index = enumerate_fibers(domain, lambda x: (x, x * x))

        self.assertTrue(index.injectivity().is_injective)
        for x in domain:
            report = index.analyze((x, x * x), {"identity": lambda state: state})
            self.assertEqual(report.feasibility, "SAT")
            self.assertEqual(report.whole_state_status, "UNIQUE")
            self.assertEqual(report.preimages, (x,))
            self.assertEqual(report.properties["identity"].status, "UNIQUE")

    def test_many_to_one_map_returns_collision_witness(self):
        domain = tuple(range(6))
        index = enumerate_fibers(domain, lambda x: x % 2)
        result = index.injectivity()

        self.assertFalse(result.is_injective)
        self.assertIsNotNone(result.collision_pair)
        left, right = result.collision_pair
        self.assertNotEqual(left, right)
        self.assertEqual(left % 2, right % 2)
        self.assertEqual(result.collision_output, left % 2)

    def test_no_preimage_is_inconsistent_not_unique(self):
        domain = tuple(range(4))
        index = enumerate_fibers(domain, lambda x: x % 2)
        report = index.analyze(7, {"identity": lambda x: x})

        self.assertEqual(report.feasibility, "UNSAT")
        self.assertEqual(report.whole_state_status, "INCONSISTENT")
        self.assertEqual(report.preimages, ())
        self.assertEqual(report.properties["identity"].status, "INCONSISTENT")

    def test_empty_domain_is_valid_and_has_no_preimages(self):
        index = enumerate_fibers((), lambda x: x)
        self.assertTrue(index.injectivity().is_injective)
        self.assertEqual(index.analyze(0).feasibility, "UNSAT")

    def test_duplicate_domain_states_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate states"):
            enumerate_fibers((0, 1, 1), lambda x: x)

    def test_non_sequence_domain_rejected(self):
        with self.assertRaisesRegex(TypeError, "explicit finite Sequence"):
            enumerate_fibers((x for x in range(3)), lambda x: x)

    def test_unhashable_states_rejected(self):
        with self.assertRaisesRegex(TypeError, "states must be hashable"):
            enumerate_fibers(([0], [1]), lambda x: 0)

    def test_unhashable_outputs_rejected(self):
        with self.assertRaisesRegex(TypeError, "unhashable output"):
            enumerate_fibers((0, 1), lambda x: [x])

    def test_unhashable_property_values_rejected(self):
        index = enumerate_fibers((0, 1), lambda x: x % 2)
        with self.assertRaisesRegex(TypeError, "unhashable value"):
            index.analyze(0, {"bad": lambda x: [x]})

    def test_property_name_must_be_nonempty(self):
        index = enumerate_fibers((0, 1), lambda x: x)
        with self.assertRaisesRegex(ValueError, "non-empty strings"):
            index.analyze(0, {"": lambda x: x})

    def test_fiber_mapping_is_read_only(self):
        index = enumerate_fibers((0, 1), lambda x: x % 2)
        with self.assertRaises(TypeError):
            index.fibers[0] = (99,)


if __name__ == "__main__":
    unittest.main()
