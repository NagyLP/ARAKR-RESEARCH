
#!/usr/bin/env python3
"""
ARAKR-RESEARCH
SHA-02 / CL-007 / R1

Unique fixed-point verification for SHA-256 compression.

Standard library only.

Run:
    python3 -m unittest -v test_cl007_fixed_point.py
"""

import unittest

MASK = 0xFFFFFFFF

K = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5,
    0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3,
    0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC,
    0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7,
    0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13,
    0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3,
    0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5,
    0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208,
    0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)


def u32(x):
    return x & MASK


def add32(*values):
    return sum(values) & MASK


def sub32(*values):
    result = values[0]
    for value in values[1:]:
        result -= value
    return result & MASK


def rotr(x, n):
    x &= MASK
    return ((x >> n) | (x << (32 - n))) & MASK


def big_sigma0(x):
    return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)


def big_sigma1(x):
    return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)


def small_sigma0(x):
    return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)


def small_sigma1(x):
    return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)


def choose(x, y, z):
    return (x & y) ^ ((~x & MASK) & z)


def majority(x, y, z):
    return (x & y) ^ (x & z) ^ (y & z)


def make_schedule(block):
    """Build the standard 64-word SHA-256 schedule."""

    if len(block) != 64:
        raise ValueError("Block must contain exactly 64 bytes")

    W = [
        int.from_bytes(block[i:i + 4], "big")
        for i in range(0, 64, 4)
    ]

    for t in range(16, 64):
        W.append(
            add32(
                small_sigma1(W[t - 2]),
                W[t - 7],
                small_sigma0(W[t - 15]),
                W[t - 16],
            )
        )

    return W


def round_forward(state, word, constant):
    """One SHA-256 working-state round."""

    a, b, c, d, e, f, g, h = state

    T1 = add32(
        h,
        big_sigma1(e),
        choose(e, f, g),
        constant,
        word,
    )

    T2 = add32(
        big_sigma0(a),
        majority(a, b, c),
    )

    return (
        add32(T1, T2),
        a, b, c,
        add32(d, T1),
        e, f, g,
    )


def round_inverse(next_state, word, constant):
    """
    Exact inverse of one SHA-256 working-state round.

    The message word and round constant must be fixed.
    """

    ap, bp, cp, dp, ep, fp, gp, hp = next_state

    a, b, c = bp, cp, dp
    e, f, g = fp, gp, hp

    T2 = add32(
        big_sigma0(a),
        majority(a, b, c),
    )

    T1 = sub32(ap, T2)

    d = sub32(ep, T1)

    h = sub32(
        T1,
        big_sigma1(e),
        choose(e, f, g),
        constant,
        word,
    )

    return (a, b, c, d, e, f, g, h)


def run_forward(state, schedule):
    for t in range(64):
        state = round_forward(state, schedule[t], K[t])
    return state


def run_inverse(state, schedule):
    for t in range(63, -1, -1):
        state = round_inverse(state, schedule[t], K[t])
    return state


def compression(state, schedule):
    working = run_forward(state, schedule)
    return tuple(
        add32(state[i], working[i])
        for i in range(8)
    )


def find_fixed_point(schedule):
    """
    Since P_M is bijective, its unique preimage of zero
    is the unique fixed point of the compression mapping.
    """

    zero = (0,) * 8
    return run_inverse(zero, schedule)


def state_hex(state):
    return "".join(f"{word:08x}" for word in state)


VECTORS = (
    {
        "name": "all_zero",
        "block": bytes(64),
        "expected": (
            "f8c9259f"
            "a4f5d787"
            "b570afa9"
            "219166a6"
            "3636fc5c"
            "30ac2891"
            "55d0cc4f"
            "fcb4b03d"
        ),
    },
    {
        "name": "all_one",
        "block": bytes([0xFF]) * 64,
        "expected": (
            "b417b44c"
            "0054344c"
            "24589201"
            "d2bf7e87"
            "ebe4f22f"
            "b3f81074"
            "457767a4"
            "b2da1640"
        ),
    },
)


class TestCL007FixedPoint(unittest.TestCase):

    def test_schedule_length(self):
        for vector in VECTORS:
            schedule = make_schedule(vector["block"])
            self.assertEqual(len(schedule), 64)
            self.assertTrue(all(0 <= x <= MASK for x in schedule))

    def test_round_inverse_exhaustive_local_structure(self):
        """
        Deterministic state samples.
        This is a regression test, not the universal proof.
        """

        samples = (
            (0,) * 8,
            (MASK,) * 8,
            tuple(range(8)),
            tuple((i * 0x11111111) & MASK for i in range(8)),
            (
                0x12345678, 0x9ABCDEF0,
                0x0F1E2D3C, 0x4B5A6978,
                0x89ABCDEF, 0xFEDCBA98,
                0x76543210, 0x01234567,
            ),
        )

        for state in samples:
            for word, constant in (
                (0, 0),
                (MASK, MASK),
                (0x12345678, 0x9ABCDEF0),
            ):
                result = round_forward(state, word, constant)
                recovered = round_inverse(
                    result, word, constant
                )
                self.assertEqual(recovered, state)

    def test_full_roundtrip(self):
        for vector in VECTORS:
            schedule = make_schedule(vector["block"])

            state = (
                0x12345678, 0x9ABCDEF0,
                0x0F1E2D3C, 0x4B5A6978,
                0x89ABCDEF, 0xFEDCBA98,
                0x76543210, 0x01234567,
            )

            final = run_forward(state, schedule)
            recovered = run_inverse(final, schedule)

            self.assertEqual(recovered, state)

    def test_zero_block_fixed_point(self):
        vector = VECTORS[0]
        schedule = make_schedule(vector["block"])

        H = find_fixed_point(schedule)

        self.assertEqual(state_hex(H), vector["expected"])

        working = run_forward(H, schedule)

        self.assertEqual(working, (0,) * 8)
        self.assertEqual(compression(H, schedule), H)

    def test_one_block_fixed_point(self):
        vector = VECTORS[1]
        schedule = make_schedule(vector["block"])

        H = find_fixed_point(schedule)

        self.assertEqual(state_hex(H), vector["expected"])

        working = run_forward(H, schedule)

        self.assertEqual(working, (0,) * 8)
        self.assertEqual(compression(H, schedule), H)

    def test_fixed_point_characterization(self):
        """
        Verify C_M(H*) = H* for every supplied vector.
        """

        for vector in VECTORS:
            schedule = make_schedule(vector["block"])
            H = find_fixed_point(schedule)

            self.assertEqual(
                compression(H, schedule),
                H,
            )

    def test_modular_arithmetic_boundaries(self):
        self.assertEqual(add32(MASK, 1), 0)
        self.assertEqual(sub32(0, 1), MASK)
        self.assertEqual(add32(MASK, MASK), MASK - 1)

    def test_distinct_vectors(self):
        a = VECTORS[0]["expected"]
        b = VECTORS[1]["expected"]

        self.assertNotEqual(a, b)


if __name__ == "__main__":
    unittest.main(verbosity=2)

