import hashlib
import random
import unittest

from sha02_genesis_reference import (
    EXPECTED_C1, EXPECTED_C2, EXPECTED_C3, SHA256_IV, SHA256_K, genesis_header
)
from sha256_round_inverse import (
    MASK32, forward_round, inverse_round, forward_schedule, inverse_schedule,
    message_schedule_words, sha256_compress, sha256_digest,
)


class SHA256RoundInverseTests(unittest.TestCase):
    def test_round_inverse_for_all_64_round_constants(self):
        state = (
            0x01234567, 0x89ABCDEF, 0x0F1E2D3C, 0x4B5A6978,
            0xFFEEDDCC, 0xBBAA9988, 0x77665544, 0x33221100,
        )
        for index, constant in enumerate(SHA256_K):
            word = (0x9E3779B9 * (index + 1)) & MASK32
            with self.subTest(round_index=index):
                transformed = forward_round(state, word, constant)
                self.assertEqual(inverse_round(transformed, word, constant), state)

    def test_edge_states_and_both_inverse_identities(self):
        edges = (
            (0,) * 8,
            (MASK32,) * 8,
            (0xAAAAAAAA, 0x55555555) * 4,
            (0, 1, 0x7FFFFFFF, 0x80000000, MASK32, 0x55555555, 0xAAAAAAAA, 2),
        )
        for state in edges:
            for word, constant in ((0, 0), (MASK32, MASK32), (1, 0x80000000)):
                with self.subTest(state=state, word=word, constant=constant):
                    out = forward_round(state, word, constant)
                    self.assertEqual(inverse_round(out, word, constant), state)
                    self.assertEqual(forward_round(inverse_round(out, word, constant), word, constant), out)

    def test_deterministic_random_round_trip_and_reverse_identity(self):
        rng = random.Random(0x1A2B3C4D)
        for index in range(2048):
            state = tuple(rng.getrandbits(32) for _ in range(8))
            word, constant = rng.getrandbits(32), rng.getrandbits(32)
            out = forward_round(state, word, constant)
            self.assertEqual(inverse_round(out, word, constant), state, index)
            arbitrary = tuple(rng.getrandbits(32) for _ in range(8))
            recovered = inverse_round(arbitrary, word, constant)
            self.assertEqual(forward_round(recovered, word, constant), arbitrary, index)

    def test_64_round_fixed_schedule_is_bijective(self):
        rng = random.Random(0x5EED2026)
        words, constants = tuple(rng.getrandbits(32) for _ in range(64)), tuple(SHA256_K)
        for _ in range(64):
            initial = tuple(rng.getrandbits(32) for _ in range(8))
            final = forward_schedule(initial, words, constants)
            self.assertEqual(inverse_schedule(final, words, constants), initial)
            arbitrary = tuple(rng.getrandbits(32) for _ in range(8))
            recovered = inverse_schedule(arbitrary, words, constants)
            self.assertEqual(forward_schedule(recovered, words, constants), arbitrary)

    def test_word_and_state_validation(self):
        for bad in (True, -1, 0x100000000, 1.5, "1"):
            with self.subTest(bad=bad):
                with self.assertRaises((TypeError, ValueError)):
                    forward_round((0,) * 8, bad, 0)
        with self.assertRaises(ValueError):
            forward_round((0,) * 7, 0, 0)
        with self.assertRaises(TypeError):
            forward_round((False,) + (0,) * 7, 0, 0)
        with self.assertRaises(ValueError):
            forward_schedule((0,) * 8, (0,) * 63, (0,) * 64)

    def test_schedule_has_exactly_64_words_and_genesis_c1_matches(self):
        header = genesis_header()
        words = message_schedule_words(header[:64])
        self.assertEqual(len(words), 64)
        self.assertEqual(
            sha256_compress(SHA256_IV, header[:64]),
            tuple(int(EXPECTED_C1[i:i+8], 16) for i in range(0, 64, 8)),
        )

    def test_fips_180_4_sha256_known_answer_examples(self):
        vectors = (
            (b"", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"),
            (b"abc", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"),
            (b"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq",
             "248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1"),
        )
        for message, expected in vectors:
            with self.subTest(message=message):
                self.assertEqual(sha256_digest(message).hex(), expected)

    def test_padding_boundaries_match_hashlib(self):
        for length in (0, 1, 55, 56, 63, 64, 65, 119, 120, 127, 128, 129):
            message = bytes((index * 37 + 11) & 0xFF for index in range(length))
            with self.subTest(message_length=length):
                self.assertEqual(sha256_digest(message), hashlib.sha256(message).digest())

    def test_genesis_sha256d_reference(self):
        header = genesis_header()
        c2, c3 = sha256_digest(header), None
        c3 = sha256_digest(c2)
        self.assertEqual(c2.hex(), EXPECTED_C2)
        self.assertEqual(c3.hex(), EXPECTED_C3)

    def test_genesis_sha256d_matches_hashlib(self):
        header = genesis_header()
        self.assertEqual(sha256_digest(header), hashlib.sha256(header).digest())
        c2 = sha256_digest(header)
        self.assertEqual(sha256_digest(c2), hashlib.sha256(c2).digest())


if __name__ == "__main__":
    unittest.main(verbosity=2)
