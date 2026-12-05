import unittest

from gi_recurrence_probe import (
    iterate_i_macro_feedback,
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

    def test_i_feedback_exponential_lower_bound_for_nonnegative_ed_inputs(self):
        cases = (
            {
                "initial": 0.5,
                "e_inputs": [0.0] * 24,
                "d_inputs": [0.0] * 24,
                "alpha": 0.0,
                "beta": 0.4,
                "delta": 0.0,
                "epsilon2": 0.1,
            },
            {
                "initial": 0.1,
                "e_inputs": [0.2] * 24,
                "d_inputs": [0.3] * 24,
                "alpha": 0.5,
                "beta": 0.2,
                "delta": 0.7,
                "epsilon2": 0.05,
            },
            {
                "initial": 1.25,
                "e_inputs": [0.0, 0.1, 0.4, 0.2] * 6,
                "d_inputs": [0.2, 0.0, 0.3, 0.1] * 6,
                "alpha": 0.1,
                "beta": 0.3,
                "delta": 0.25,
                "epsilon2": 0.08,
            },
        )

        for case in cases:
            with self.subTest(case=case):
                values = iterate_i_macro_feedback(**case)
                for step, actual in enumerate(values):
                    lower_bound = (
                        case["initial"]
                        * (1.0 + case["epsilon2"] * case["beta"]) ** step
                    )
                    tolerance = 1e-12 * max(1.0, abs(lower_bound))
                    self.assertGreaterEqual(actual + tolerance, lower_bound)
                    self.assertGreater(actual, 0.0)

    def test_i_feedback_equals_lower_bound_when_other_inputs_are_zero(self):
        initial = 0.75
        beta = 0.4
        epsilon2 = 0.1
        steps = 30
        values = iterate_i_macro_feedback(
            initial,
            [0.0] * steps,
            [0.0] * steps,
            alpha=0.0,
            beta=beta,
            delta=0.0,
            epsilon2=epsilon2,
        )
        expected = initial * (1.0 + epsilon2 * beta) ** steps
        self.assertAlmostEqual(values[-1], expected, places=12)

    def test_i_feedback_matches_discrete_closed_form_solution(self):
        initial = 0.65
        e_inputs = [0.1, 0.2, 0.05, 0.4, 0.3]
        d_inputs = [0.2, 0.0, 0.1, 0.2, 0.05]
        alpha = 0.3
        beta = 0.25
        delta = 0.4
        epsilon2 = 0.12
        q = 1.0 + epsilon2 * beta

        values = iterate_i_macro_feedback(
            initial, e_inputs, d_inputs, alpha, beta, delta, epsilon2
        )

        for step, actual in enumerate(values):
            forcing_sum = sum(
                q ** (step - 1 - k)
                * (alpha * e_inputs[k] + delta * d_inputs[k])
                for k in range(step)
            )
            expected = (q**step) * initial + epsilon2 * forcing_sum
            self.assertAlmostEqual(actual, expected, places=12)

    def test_i_feedback_beta_zero_has_no_self_amplification(self):
        initial = 0.75
        steps = 20
        values = iterate_i_macro_feedback(
            initial,
            [0.0] * steps,
            [0.0] * steps,
            alpha=0.0,
            beta=0.0,
            delta=0.0,
            epsilon2=0.1,
        )
        self.assertTrue(all(value == initial for value in values))

    def test_i_feedback_negative_beta_can_contract_without_other_inputs(self):
        initial = 0.8
        beta = -0.5
        epsilon2 = 0.1
        steps = 20
        q = 1.0 + epsilon2 * beta
        self.assertGreater(q, 0.0)
        self.assertLess(q, 1.0)

        values = iterate_i_macro_feedback(
            initial,
            [0.0] * steps,
            [0.0] * steps,
            alpha=0.0,
            beta=beta,
            delta=0.0,
            epsilon2=epsilon2,
        )
        self.assertAlmostEqual(values[-1], initial * (q**steps), places=12)
        self.assertLess(values[-1], initial)

    def test_i_feedback_rejects_mismatched_input_lengths(self):
        with self.assertRaises(ValueError):
            iterate_i_macro_feedback(
                1.0, [0.1, 0.2], [0.1], 0.5, 0.2, 0.3, 0.1
            )

    def test_zero_input_freezes_i_and_d_branches(self):
        i_values = iterate_i_constant_input(7.0, 0.0, 0.5, 20)
        d_values = iterate_d_constant_product(9.0, 0.0, 4.0, 0.5, 20)
        self.assertTrue(all(v == 7.0 for v in i_values))
        self.assertTrue(all(v == 9.0 for v in d_values))


    def test_i_feedback_homogeneous_stability_across_full_q_regimes(self):
        # q = 1 + epsilon2 * beta. With zero forcing, I_n = q**n * I_0.
        # This covers positive/negative, stable/neutral/unstable multipliers.
        epsilon2 = 0.1
        initial = 1.0
        steps = 20
        cases = (
            (-1.1, "negative unstable"),
            (-1.0, "negative neutral"),
            (-0.5, "negative stable"),
            (0.0, "zero multiplier"),
            (0.5, "positive stable"),
            (1.0, "positive neutral"),
            (1.1, "positive unstable"),
        )
        for q, label in cases:
            beta = (q - 1.0) / epsilon2
            with self.subTest(q=q, regime=label):
                values = iterate_i_macro_feedback(
                    initial,
                    [0.0] * steps,
                    [0.0] * steps,
                    alpha=0.0,
                    beta=beta,
                    delta=0.0,
                    epsilon2=epsilon2,
                )
                for n, actual in enumerate(values):
                    self.assertAlmostEqual(actual, initial * (q**n), places=11)
                if abs(q) < 1.0:
                    self.assertLess(abs(values[-1]), abs(initial))
                elif abs(q) == 1.0:
                    self.assertAlmostEqual(abs(values[-1]), abs(initial), places=11)
                else:
                    self.assertGreater(abs(values[-1]), abs(initial))

    def test_i_feedback_constant_forcing_converges_to_nonzero_fixed_point_when_abs_q_lt_1(self):
        # Constant g = alpha*E + delta*D. For beta != 0:
        # I* = -g/beta, I_n = I* + q**n * (I_0 - I*).
        epsilon2 = 0.1
        initial = 0.65
        forcing = 0.4
        steps = 60
        for q in (-0.5, 0.0, 0.5):
            beta = (q - 1.0) / epsilon2
            with self.subTest(q=q):
                values = iterate_i_macro_feedback(
                    initial,
                    [forcing] * steps,
                    [0.0] * steps,
                    alpha=1.0,
                    beta=beta,
                    delta=0.0,
                    epsilon2=epsilon2,
                )
                fixed_point = -forcing / beta
                for n, actual in enumerate(values):
                    expected = fixed_point + (q**n) * (initial - fixed_point)
                    self.assertAlmostEqual(actual, expected, places=11)
                self.assertAlmostEqual(values[-1], fixed_point, places=10)

    def test_i_feedback_beta_zero_with_constant_forcing_grows_linearly(self):
        epsilon2 = 0.1
        initial = 0.7
        forcing = 0.4
        steps = 25
        values = iterate_i_macro_feedback(
            initial,
            [forcing] * steps,
            [0.0] * steps,
            alpha=1.0,
            beta=0.0,
            delta=0.0,
            epsilon2=epsilon2,
        )
        for n, actual in enumerate(values):
            self.assertAlmostEqual(actual, initial + epsilon2 * forcing * n, places=12)

if __name__ == "__main__":
    unittest.main(verbosity=2)
