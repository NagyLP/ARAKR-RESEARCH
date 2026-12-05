import unittest

from gi_recurrence_probe import (
    iterate_d_constant_product,
    iterate_e_constant_target,
    iterate_i_constant_input,
)


class GIRawRecurrenceProbeTests(unittest.TestCase):
    def test_e_branch_converges_for_0_lt_epsilon_lt_2(self):
        for epsilon1 in (0.1, 0.5, 1.0, 1.9):
            with self.subTest(epsilon1=epsilon1):
                values = iterate_e_constant_target(10.0, 3.0, epsilon1, 200)
                self.assertLess(abs(values[-1] - 3.0), 1e-6)

    def test_e_branch_does_not_converge_at_epsilon_2(self):
        values = iterate_e_constant_target(10.0, 3.0, 2.0, 10)
        self.assertAlmostEqual(values[-1], 10.0)

    def test_i_branch_linear_growth_for_constant_positive_r_macro(self):
        values = iterate_i_constant_input(2.0, 0.5, 0.2, 100)
        self.assertAlmostEqual(values[-1], 12.0)

    def test_d_branch_linear_growth_for_constant_positive_luck_h9(self):
        values = iterate_d_constant_product(1.0, 2.0, 3.0, 0.25, 40)
        self.assertAlmostEqual(values[-1], 61.0)

    def test_zero_input_freezes_i_and_d_branches(self):
        i_values = iterate_i_constant_input(7.0, 0.0, 0.5, 20)
        d_values = iterate_d_constant_product(9.0, 0.0, 4.0, 0.5, 20)
        self.assertTrue(all(v == 7.0 for v in i_values))
        self.assertTrue(all(v == 9.0 for v in d_values))


if __name__ == "__main__":
    unittest.main(verbosity=2)
