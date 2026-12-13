from __future__ import annotations

import random
import unittest

import z3

from sha256_round_inverse import MASK32, SHA256_K, forward_round
from cl007_bitvector import verify_collision_pair

from cl007_bidirectional import (
    build_bidirectional_fixed_target_alternate_preimage_query,
    forward_working_bv,
    inverse_working_bv,
    solve_bidirectional_fixed_target_alternate_preimage,
)
from cl007_differential import (
    apply_modular_delta,
    boolean_derivative,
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
    K,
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


def _independent_compress_r(state, schedule, rounds):
    initial = tuple(value & MASK32 for value in state)
    working = initial
    for t in range(rounds):
        working = forward_round(working, schedule[t], SHA256_K[t])
    return tuple((initial[i] + working[i]) & MASK32 for i in range(8))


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

    def test_one_bit_boolean_derivative_against_direct_forward_difference(self):
        rng = random.Random(0xB001EA)
        state = tuple(rng.getrandbits(32) for _ in range(8))
        for rounds in (1, 3):
            for word_index in (0, 3, 7):
                for bit_index in (0, 7, 15, 31):
                    flipped = list(state)
                    flipped[word_index] ^= 1 << bit_index
                    with self.subTest(
                        rounds=rounds, word_index=word_index, bit_index=bit_index
                    ):
                        expected_compression = xor_difference(
                            compress_r(state, self.W, rounds),
                            compress_r(flipped, self.W, rounds),
                        )
                        expected_working = xor_difference(
                            forward_r(state, self.W, rounds),
                            forward_r(flipped, self.W, rounds),
                        )
                        self.assertEqual(
                            boolean_derivative(
                                state, word_index, bit_index, self.W, rounds
                            ),
                            expected_compression,
                        )
                        self.assertEqual(
                            boolean_derivative(
                                state, word_index, bit_index, self.W, rounds,
                                include_feedforward=False,
                            ),
                            expected_working,
                        )
        with self.assertRaises(ValueError):
            boolean_derivative(state, 8, 0, self.W, 1)
        with self.assertRaises(ValueError):
            boolean_derivative(state, 0, 32, self.W, 1)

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

    def test_unconstrained_r1_r2_solver_witnesses_regression(self):
        # New unpinned T3 solver witnesses from Actions run 49053406522.
        # These are free-start reduced-round compression collisions, not
        # SHA-256 message/digest collisions.
        vectors = (
            (
                1,
                (0x00380010, 0x40D00083, 0x5004175B, 0x00000000,
                 0x2500CCFA, 0x13EFEF03, 0x03BF3749, 0x00000000),
                (0x048101D4, 0x3C86FEBF, 0x544D191F, 0xFBB6FE3C,
                 0x2D00DCB9, 0x0BEFDF44, 0x0BBF4708, 0xF7FFF041),
                (0xC039B23A, 0x41080093, 0x90D417DE, 0x5004175B,
                 0xC4643D4D, 0x38F0BBFD, 0x17AF264C, 0x03BF3749),
                (0x044901C4, 0x08000FBF),
            ),
            (
                2,
                (0x01494557, 0x4B5C3218, 0x6A0E8807, 0x2C1692A1,
                 0x7A052068, 0x4E28C036, 0x57D80038, 0xEC17FEE0),
                (0x41554597, 0x94944668, 0x2A0287C7, 0xE2DE7E51,
                 0x418C00A9, 0x6F5B3036, 0x90511FF7, 0xCAE58EE0),
                (0x5B610792, 0xF4FB2B89, 0x6B57CD5E, 0x7772C4B9,
                 0x5ABFC54C, 0x08934517, 0xD1DD20A0, 0x3A40BF16),
                (0x400C0040, 0x49381450, 0xC786E041, 0x21327000),
            ),
        )
        for rounds, left, right, expected_output, expected_parameters in vectors:
            with self.subTest(rounds=rounds):
                delta = modular_difference(left, right)
                self.assertEqual(
                    t3_parameters_from_delta(rounds, delta),
                    expected_parameters,
                )
                evaluated = evaluate_differential_pair(
                    left, delta, self.W, rounds
                )
                self.assertTrue(evaluated.is_collision)
                self.assertEqual(evaluated.right_state, right)
                self.assertEqual(evaluated.left_compression, expected_output)
                self.assertEqual(evaluated.right_compression, expected_output)

                independent_left = _independent_compress_r(left, self.W, rounds)
                independent_right = _independent_compress_r(right, self.W, rounds)
                self.assertEqual(independent_left, expected_output)
                self.assertEqual(independent_right, expected_output)
                self.assertEqual(
                    verify_collision_pair(left, right, self.W, rounds),
                    expected_output,
                )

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
                                                 K[t])
                with self.subTest(rounds=rounds, split=split):
                    self.assertEqual(forward_mid, backward_mid)
                    self.assertEqual(
                        compress_r(state, self.W, rounds), target
                    )


if __name__ == "__main__":
    unittest.main()
