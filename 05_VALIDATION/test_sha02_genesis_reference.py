import unittest

from sha02_genesis_reference import (
    EXPECTED_C1,
    EXPECTED_C2,
    EXPECTED_C3,
    EXPECTED_DISPLAY_HASH,
    arith_uint256_value_from_digest,
    calculate_genesis,
    genesis_header(),
    sha256_compress,
    SHA256_IV,
)


class SHA02GenesisReferenceTests(unittest.TestCase):
    def test_header_is_80_bytes(self):
        header = genesis_header()
        self.assertEqual(len(header), 80)
        self.assertEqual(header[:4].hex(), "01000000")
        self.assertEqual(header[4:36], bytes(32))
        self.assertEqual(header[72:76].hex(), "ffff001d")
        self.assertEqual(header[76:80].hex(), "1dac2b7c")

    def test_c1_midstate_matches_master_r1(self):
        result = calculate_genesis()
        self.assertEqual(result.c1_midstate.hex(), EXPECTED_C1)

    def test_c2_first_digest_matches_master_r1(self):
        result = calculate_genesis()
        self.assertEqual(result.c2_first_sha256.hex(), EXPECTED_C2)

    def test_c3_second_digest_matches_master_r1(self):
        result = calculate_genesis()
        self.assertEqual(result.c3_second_sha256.hex(), EXPECTED_C3)

    def test_displayed_hash_reverses_raw_c3(self):
        result = calculate_genesis()
        self.assertEqual(result.c3_second_sha256[::-1].hex(), EXPECTED_DISPLAY_HASH)
        self.assertEqual(result.displayed_hash, EXPECTED_DISPLAY_HASH)

    def test_uint256_pow_interpretation_is_little_endian(self):
        result = calculate_genesis()
        integer = arith_uint256_value_from_digest(result.c3_second_sha256)
        self.assertEqual(f"{integer:064x}", EXPECTED_DISPLAY_HASH)

    def test_compression_rejects_bad_lengths(self):
        with self.assertRaises(ValueError):
            sha256_compress(SHA256_IV, bytes(63))
        with self.assertRaises(ValueError):
            sha256_compress(SHA256_IV[:-1], bytes(64))

if __name__ == "__main__":
    unittest.main(verbosity=2)
