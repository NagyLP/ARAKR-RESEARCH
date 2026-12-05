import hashlib
import unittest

from keccak_ref import (
    bytepad,
    encode_string,
    left_encode,
    right_encode,
    shake256,
    tuplehash256,
)


class KeccakReferenceTests(unittest.TestCase):
    def test_left_right_encode_examples(self):
        self.assertEqual(left_encode(0), bytes.fromhex("01 00"))
        self.assertEqual(right_encode(0), bytes.fromhex("00 01"))
        self.assertEqual(left_encode(168), bytes.fromhex("01 A8"))
        self.assertEqual(right_encode(512), bytes.fromhex("02 00 02"))

    def test_encode_string(self):
        self.assertEqual(encode_string(b"abc"), bytes.fromhex("01 18 61 62 63"))

    def test_bytepad_size(self):
        value = encode_string(b"TupleHash") + encode_string(b"")
        padded = bytepad(value, 136)
        self.assertEqual(len(padded) % 136, 0)
        self.assertEqual(padded[:2], bytes.fromhex("01 88"))

    def test_shake256_empty_nist_known_answer_512_bits(self):
        expected = bytes.fromhex(
            "46b9dd2b0ba88d13233b3feb743eeb243fcd52ea62b81b82"
            "b50c27646ed5762fd75dc4ddd8c0f200cb05019d67b592f6"
            "fc821c49479ab48640292eacb3b7c4be"
        )
        self.assertEqual(shake256(b"", 64), expected)

    def test_shake256_1024_bits_matches_hashlib(self):
        message = b"ARAKR SHAKE256 1024-bit test input v1"
        expected = hashlib.shake_256(message).digest(128)
        actual = shake256(message, 128)
        self.assertEqual(len(actual), 128)
        self.assertEqual(actual, expected)

    def test_shake256_output_prefix_property(self):
        message = b"ARAKR XOF prefix check"
        self.assertEqual(shake256(message, 64), shake256(message, 128)[:64])

    def test_tuplehash256_nist_sample_4(self):
        # NIST TupleHash sample #4: security strength 256, L=512, S=empty.
        expected = bytes.fromhex(
            "CFB7058CACA5E668F81A12A20A2195CE"
            "97A925F1DBA3E7449A56F82201EC6073"
            "11AC2696B1AB5EA2352DF1423BDE7BD4"
            "BB78C9AED1A853C78672F9EB23BBE194"
        )
        actual = tuplehash256(
            [bytes.fromhex("000102"), bytes.fromhex("101112131415")],
            512,
            b"",
        )
        self.assertEqual(actual, expected)

    def test_tuple_boundaries_change_digest(self):
        first = tuplehash256([b"abc", b"d"], 256)
        second = tuplehash256([b"ab", b"cd"], 256)
        self.assertNotEqual(first, second)

    def test_arark_tuplehash1024_output_length_and_determinism(self):
        items = [
            b"ARAKR-GI-STATE",
            b"schema-version-1",
            b"E=1.0",
            b"I=2.0",
            b"D=3.0",
        ]
        customization = b"ARAKR-GI-STATE-DIGEST-1024-V1"
        first = tuplehash256(items, 1024, customization)
        second = tuplehash256(items, 1024, customization)
        self.assertEqual(len(first), 128)
        self.assertEqual(first, second)

    def test_rejects_non_byte_aligned_output(self):
        with self.assertRaises(ValueError):
            tuplehash256([b"x"], 257)


    def test_integer_parameters_reject_booleans(self):
        invalid_cases = (
            ("left_encode", lambda: left_encode(True)),
            ("right_encode", lambda: right_encode(True)),
            ("bytepad width", lambda: bytepad(b"x", True)),
            ("SHAKE256 output length", lambda: shake256(b"x", True)),
            ("TupleHash output length False", lambda: tuplehash256([b"x"], False)),
        )
        for label, operation in invalid_cases:
            with self.subTest(parameter=label):
                with self.assertRaises(ValueError):
                    operation()

        # True must be rejected as a type, not merely as a non-byte-aligned int.
        with self.assertRaisesRegex(ValueError, "output_bits must satisfy"):
            tuplehash256([b"x"], True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
