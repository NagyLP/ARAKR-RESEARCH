from __future__ import annotations
import unittest
from cl007_multirc_probe import abc_schedule, compress_r
from cl007_structure_analyzer import compare_pair_differences, higher_order_boolean_derivative, one_bit_influence_profile
from cl007_differential import boolean_derivative

class TestDifferentialStructureAnalyzer(unittest.TestCase):
    def setUp(self):
        self.schedule = abc_schedule()
        self.state = (0x12345678, 0x9ABCDEF0, 1, 2, 3, 4, 5, 6)

    def test_first_order_matches_existing_boolean_derivative(self):
        position = (2, 17)
        actual = higher_order_boolean_derivative(self.state, (position,), self.schedule, 3)
        expected = boolean_derivative(self.state, position[0], position[1], self.schedule, 3)
        self.assertEqual(actual, expected)

    def test_second_order_is_exact_four_corner_xor(self):
        first, second = (0, 3), (6, 27)
        actual = higher_order_boolean_derivative(self.state, (first, second), self.schedule, 2)
        base = list(self.state)
        left = list(self.state); left[first[0]] ^= 1 << first[1]
        right = list(self.state); right[second[0]] ^= 1 << second[1]
        both = list(self.state); both[first[0]] ^= 1 << first[1]; both[second[0]] ^= 1 << second[1]
        outputs = [compress_r(x, self.schedule, 2) for x in (base, left, right, both)]
        expected = tuple(outputs[0][i] ^ outputs[1][i] ^ outputs[2][i] ^ outputs[3][i] for i in range(8))
        self.assertEqual(actual, expected)

    def test_sparse_influence_profile(self):
        rows = one_bit_influence_profile(self.state, self.schedule, 1, positions=((0, 0), (7, 31)))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0].input_position, (0, 0))
        for row in rows:
            self.assertEqual(len(row.output_delta_words), 8)
            self.assertTrue(all(0 <= word < 2**32 for word in row.output_delta_words))

    def test_default_profile_covers_all_256_input_bits(self):
        rows = one_bit_influence_profile(self.state, self.schedule, 1)
        self.assertEqual(len(rows), 256)
        self.assertEqual(rows[0].input_position, (0, 0))
        self.assertEqual(rows[-1].input_position, (7, 31))

    def test_modular_and_xor_pair_differences_remain_separate(self):
        result = compare_pair_differences((0,) * 8, (1,) * 8, self.schedule, 1)
        self.assertEqual(len(result.modular), 8)
        self.assertEqual(len(result.xor), 8)
        self.assertNotEqual(result.modular, result.xor)

    def test_invalid_or_excessive_derivative_order_rejected(self):
        with self.assertRaises(ValueError):
            higher_order_boolean_derivative(self.state, (), self.schedule, 1)
        with self.assertRaises(ValueError):
            higher_order_boolean_derivative(self.state, tuple((0, bit) for bit in range(9)), self.schedule, 1)
        with self.assertRaises(ValueError):
            higher_order_boolean_derivative(self.state, ((0, 1), (0, 1)), self.schedule, 1)

if __name__ == "__main__":
    unittest.main()
