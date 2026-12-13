from __future__ import annotations

import random
import unittest

import z3

from cl007_bidirectional import (
    build_bidirectional_fixed_target_alternate_preimage_query,
    forward_working_bv,
    inverse_working_bv,
    solve_bidirectional_fixed_target_alternate_preimage,
)
from cl007_differential import (
    apply_modular_delta,
    build_t3_differential_collision_query,
    evaluate_differential_pair,
    modular_difference,
    solve_t3_differential_collision_query,
    t3_delta_from_parameters,
    t3_parameters_from_delta,
    xor_difference,
)
from cl007_multirc_probe import (
    MASK,
    COUNTEREXAMPLE_R1,
    COUNTEREXAMPLE_R2,
    abc_schedule,
    compress_r,
    forward_r,
)


def _bv_state(values):
    return tuple(z3.BitVecVal(value & MASK, 32) for value in values)


def _eval_state(expressions):
    result = []
    for expression in expressions:
        reduced = z3.simplify(expression)
        if not z3.is_bv_value(reduced):
            raise AssertionError("expression did not simplify to a concrete 32-bit word")
        result.append(reduced.as_long())
    return tuple(result)


class TestCL007DifferentialModel(unittest.TestCase):
    def setUp(self):
        self.W = abc_schedule()

    def test_t3_parameterization_round_1_2_3(self):
        cases = (
            (1, (0x12345678, 0x89ABCDEF)),
            (2, (0x12345678, 0x89ABCDEF, 0x0F1E2D3C, 0x4B5A6978)),
            (3, (1, 2, 3, 4, 5, 6)),
        )
        for rounds, parameters in cases:
            with self.subTest(rounds=rounds):
                delta = t3_delta_from_parameters(rounds, parameters)
                self.assertEqual(len(delta), 8)
                self.assertEqual(
                    t3_parameters_from_delta(rounds, delta),
                    tuple(value & MASK for value in parameters),
                )

    def test_t3_rejects_delta_outside_declared_subgroup(self):
        with self.assertRaises(ValueError):
            t3_parameters_from_delta(3, (1, 2, 3, 4, 5, 6, 7, 8))
        with self.assertRaises(ValueError):
            t3_delta_from_parameters(4, (1,) * 8)

    def test_modular_and_xor_differences_are_distinct(self):
        left = (0x7FFFFFFF,)
        right = (0x80000000,)
        self.assertEqual(modular_difference(left, right), (1,))
        self.assertEqual(xor_difference(left, right), (0xFFFFFFFF,))

    def test_pair_differential_identity_random_states(self):
        rng = random.Random(20261213)
        for rounds in (1, 2, 3, 64):
            for sample in range(8):
                state = tuple(rng.getrandbits(32) for _ in range(8))
                delta = tuple(rng.getrandbits(32) for _ in range(8))
                with self.subTest(rounds=rounds, sample=sample):
                    result = evaluate_differential_pair(
                        state, delta, self.W, rounds
                    )
                    expected = modular_difference(
                        result.left_compression, result.right_compression
                    )
                    self.assertEqual(result.collision_residual, expected)
                    self.assertEqual(
                        result.right_state,
                        apply_modular_delta(state, delta),
                    )
                    self.assertEqual(result.is_collision, expected == (0,) * 8)

    def test_archived_r1_r2_pairs_have_t3_differences(self):
        for rounds, example in (
            (1, COUNTEREXAMPLE_R1),
            (2, COUNTEREXAMPLE_R2),
        ):
            with self.subTest(rounds=rounds):
                left = example["H1"]
                right = example["H2"]
                delta = modular_difference(left, right)
                parameters = t3_parameters_from_delta(rounds, delta)
                self.assertEqual(t3_delta_from_parameters(rounds, parameters), delta)
                result = evaluate_differential_pair(left, delta, self.W, rounds)
                self.assertTrue(result.is_collision)
                self.assertEqual(result.left_compression, example["C"])
                self.assertEqual(result.right_compression, example["C"])

    def test_t3_z3_formula_accepts_archived_pairs_pinned(self):
        # Formula-acceptance test only: the published state and parameters are pinned.
        for rounds, example in (
            (1, COUNTEREXAMPLE_R1),
            (2, COUNTEREXAMPLE_R2),
        ):
            with self.subTest(rounds=rounds):
                left = example["H1"]
                right = example["H2"]
                parameters = t3_parameters_from_delta(
                    rounds, modular_difference(left, right)
                )
                query = build_t3_differential_collision_query(self.W, rounds)
                query.solver.add(*[
                    query.state[i] == z3.BitVecVal(left[i], 32)
                    for i in range(8)
                ])
                query.solver.add(*[
                    query.parameters[i] == z3.BitVecVal(parameters[i], 32)
                    for i in range(2 * rounds)
                ])
                result = solve_t3_differential_collision_query(query)
                self.assertEqual(result.status, "DIFFERENTIAL_COLLISION_FOUND")
                self.assertEqual(result.left_state, left)
                self.assertEqual(result.right_state, right)
                self.assertEqual(result.common_output, example["C"])
                self.assertEqual(len(result.formula_sha256), 64)


class TestCL007BidirectionalModel(unittest.TestCase):
    def setUp(self):
        self.W = abc_schedule()

    def test_symbolic_forward_inverse_roundtrip(self):
        rng = random.Random(20261214)
        for rounds in (1, 2, 3, 64):
            state = tuple(rng.getrandbits(32) for _ in range(8))
            with self.subTest(rounds=rounds):
                forward = forward_working_bv(
                    _bv_state(state), self.W, 0, rounds
                )
                self.assertEqual(_eval_state(forward), forward_r(state, self.W, rounds))
                recovered = inverse_working_bv(forward, self.W, 0, rounds)
                self.assertEqual(_eval_state(recovered), state)

    def test_bidirectional_query_accepts_archived_r1_r2_pairs_pinned(self):
        # These tests pin an already-known alternate state; they are not searches.
        cases = (
            (1, COUNTEREXAMPLE_R1, 0),
            (1, COUNTEREXAMPLE_R1, 1),
            (2, COUNTEREXAMPLE_R2, 1),
            (2, COUNTEREXAMPLE_R2, 2),
        )
        for rounds, example, split in cases:
            with self.subTest(rounds=rounds, split=split):
                query = build_bidirectional_fixed_target_alternate_preimage_query(
                    example["H1"], self.W, rounds, split
                )
                alternate = example["H2"]
                query.solver.add(*[
                    query.candidate[i] == z3.BitVecVal(alternate[i], 32)
                    for i in range(8)
                ])
                result = solve_bidirectional_fixed_target_alternate_preimage(query)
                self.assertEqual(result.status, "ALTERNATE_PREIMAGE_FOUND")
                self.assertEqual(result.alternate_preimage, alternate)
                self.assertEqual(result.midpoint_state,
                                 forward_r(alternate, self.W, split))
                self.assertEqual(len(result.formula_sha256), 64)

    def test_bidirectional_query_rejects_invalid_split(self):
        with self.assertRaises(ValueError):
            build_bidirectional_fixed_target_alternate_preimage_query(
                COUNTEREXAMPLE_R1["H1"], self.W, 1, 2
            )

    def test_direct_and_bidirectional_midpoint_identity(self):
        rng = random.Random(0xB1D1)
        for rounds in (1, 2, 3, 8):
            state = tuple(rng.getrandbits(32) for _ in range(8))
            target = compress_r(state, self.W, rounds)
            final_working = tuple(
                (target[i] - state[i]) & MASK for i in range(8)
            )
            for split in sorted(set((0, rounds // 2, rounds))):
                forward_mid = forward_r(state, self.W, split)
                backward_mid = final_working
                from sha256_round_inverse import inverse_round
                for t in range(rounds - 1, split - 1, -1):
                    backward_mid = inverse_round(backward_mid, self.W[t],
                                                 __import__("cl007_multirc_probe").K[t])
                with self.subTest(rounds=rounds, split=split):
                    self.assertEqual(forward_mid, backward_mid)
                    self.assertEqual(
                        compress_r(state, self.W, rounds), target
                    )


if __name__ == "__main__":
    unittest.main()
