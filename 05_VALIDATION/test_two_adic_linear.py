from __future__ import annotations

import unittest

from two_adic_linear import (
    solve_diagonal_system,
    solve_scalar_congruence,
    valuation_2,
)

class TestTwoAdicLinear(unittest.TestCase):
    def test_scalar_solver_exhaustive_small_moduli(self):
        for n in range(1, 7):
            modulus = 1 << n
            for a in range(modulus):
                for b in range(modulus):
                    result = solve_scalar_congruence(a, b, n)
                    brute = [x for x in range(modulus) if (a * x - b) % modulus == 0]
                    self.assertEqual(result.solvable, bool(brute), (n, a, b))
                    self.assertEqual(result.solution_count, len(brute), (n, a, b))
                    if brute:
                        self.assertEqual(set(result.iter_solutions()), set(brute))
                        self.assertTrue(all(result.contains(x) for x in brute))
                    else:
                        self.assertEqual(list(result.iter_solutions()), [])

    def test_two_x_zero_has_two_solutions_mod_2_32(self):
        result = solve_scalar_congruence(2, 0, 32)
        self.assertTrue(result.solvable)
        self.assertEqual(result.valuation, 1)
        self.assertEqual(result.solution_count, 2)
        self.assertEqual(set(result.iter_solutions()), {0, 1 << 31})

    def test_two_x_odd_rhs_has_no_solution(self):
        result = solve_scalar_congruence(2, 1, 32)
        self.assertFalse(result.solvable)
        self.assertEqual(result.solution_count, 0)

    def test_zero_coefficient(self):
        all_values = solve_scalar_congruence(0, 0, 8)
        no_values = solve_scalar_congruence(0, 1, 8)
        self.assertEqual(all_values.solution_count, 256)
        self.assertTrue(all_values.contains(255))
        self.assertFalse(no_values.solvable)

    def test_odd_coefficient_is_unit(self):
        result = solve_scalar_congruence(3, 7, 32)
        self.assertTrue(result.solvable)
        self.assertEqual(result.valuation, 0)
        self.assertEqual(result.solution_count, 1)
        x, = tuple(result.iter_solutions())
        self.assertEqual((3 * x - 7) % (1 << 32), 0)

    def test_valuation_boundaries(self):
        self.assertEqual(valuation_2(0, 32), 32)
        self.assertEqual(valuation_2(1, 32), 0)
        self.assertEqual(valuation_2(8, 32), 3)
        self.assertEqual(valuation_2(1 << 31, 32), 31)

    def test_diagonal_system_kernel_count(self):
        solvable, count = solve_diagonal_system((1, 2), (2, 12), 3, 8)
        self.assertTrue(solvable)
        self.assertEqual(count, 1 << (1 + 2 + 8))
        solvable, count = solve_diagonal_system((1,), (1,), 2, 8)
        self.assertFalse(solvable)
        self.assertEqual(count, 0)

if __name__ == "__main__":
    unittest.main()
