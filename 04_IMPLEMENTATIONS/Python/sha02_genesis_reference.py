"""Bitcoin Genesis SHA-256d reference calculations for ARAKR SHA-02.

This module creates the canonical 80-byte Bitcoin mainnet Genesis header,
computes its first and second SHA-256 digests, and independently computes the
SHA-256 compression state after the first 64-byte block (C1 midstate).

The compression routine is a transparent Python reference. The digest path
uses Python hashlib and is NOT a native Bitcoin Core execution.
"""
from __future__ import annotations

import hashlib
import struct
from dataclasses import dataclass

MASK32 = 0xFFFFFFFF

SHA256_K = (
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

SHA256_IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)

# MASTER-R1 immutable references. These strings are intentionally not
# generated from one another in this source module.
EXPECTED_C1 = "bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b"
EXPECTED_C2 = "af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d"
EXPECTED_C3 = "6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000"
EXPECTED_DISPLAY_HASH = "000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f"
EXPECTED_MERKLE_DISPLAY = "4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b"


def _ror32(value: int, shift: int) -> int:
    return ((value >> shift) | (value << (32 - shift))) & MASK32


def sha256_compress(state: tuple[int, ...], block: bytes) -> tuple[int, ...]:
    """Apply one FIPS 180-4 SHA-256 compression block to an 8-word state."""
    if len(state) != 8:
        raise ValueError("SHA-256 state must contain exactly 8 words")
    if len(block) != 64:
        raise ValueError("SHA-256 compression block must be exactly 64 bytes")

    w = list(struct.unpack(">16I", block)) + [0] * 48
    for i in range(16, 64):
        s0 = _ror32(w[i - 15], 7) ^ _ror32(w[i - 15], 18) ^ (w[i - 15] >> 3)
        s1 = _ror32(w[i - 2], 17) ^ _ror32(w[i - 2], 19) ^ (w[i - 2] >> 10)
        w[i] = (w[i - 16] + s0 + w[i - 7] + s1) & MASK32

    a, b, c, d, e, f, g, h = state
    for i in range(64):
        big1 = _ror32(e, 6) ^ _ror32(e, 11) ^ _ror32(e, 25)
        choose = (e & f) ^ ((~e) & g)
        t1 = (h + big1 + choose + SHA256_K[i] + w[i]) & MASK32
        big0 = _ror32(a, 2) ^ _ror32(a, 13) ^ _ror32(a, 22)
        majority = (a & b) ^ (a & c) ^ (b & c)
        t2 = (big0 + majority) & MASK32
        h, g, f, e, d, c, b, a = (
            g, f, e, (d + t1) & MASK32,
            c, b, a, (t1 + t2) & MASK32,
        )

    return tuple((x + y) & MASK32 for x, y in zip(state, (a, b, c, d, e, f, g, h)))


def genesis_header() -> bytes:
    """Return the serialized 80-byte mainnet Genesis block header."""
    version = struct.pack("<i", 1)
    previous_block = bytes(32)
    # uint256 serializes its internal raw byte order; SetHex/ToString use
    # the reversed human-facing hex representation.
    merkle_root_internal = bytes.fromhex(EXPECTED_MERKLE_DISPLAY)[::-1]
    timestamp = struct.pack("<I", 1231006505)
    compact_target = struct.pack("<I", 0x1D00FFFF)
    nonce = struct.pack("<I", 2083236893)
    header = version + previous_block + merkle_root_internal + timestamp + compact_target + nonce
    if len(header) != 80:
        raise AssertionError(f"Genesis header must be 80 bytes, got {len(header)}")
    return header


@dataclass(frozen=True)
class GenesisResult:
    header: bytes
    c1_midstate: bytes
    c2_first_sha256: bytes
    c3_second_sha256: bytes
    displayed_hash: str


def calculate_genesis() -> GenesisResult:
    header = genesis_header()
    state_after_first_block = sha256_compress(SHA256_IV, header[:64])
    c1 = struct.pack(">8I", *state_after_first_block)
    c2 = hashlib.sha256(header).digest()
    c3 = hashlib.sha256(c2).digest()
    return GenesisResult(
        header=header,
        c1_midstate=c1,
        c2_first_sha256=c2,
        c3_second_sha256=c3,
        displayed_hash=c3[::-1].hex(),
    )


def arith_uint256_value_from_digest(raw_digest: bytes) -> int:
    """Interpret uint256 raw bytes as the little-endian 256-bit PoW integer."""
    if len(raw_digest) != 32:
        raise ValueError("uint256 digest must contain exactly 32 bytes")
    return int.from_bytes(raw_digest, "little", signed=False)


def main() -> int:
    result = calculate_genesis()
    print(f"header_bytes={len(result.header)}")
    print(f"header_hex={result.header.hex()}")
    print(f"C1_MIDSTATE={result.c1_midstate.hex()}")
    print(f"C2={result.c2_first_sha256.hex()}")
    print(f"C3={result.c3_second_sha256.hex()}")
    print(f"DISPLAYED_GENESIS_HASH={result.displayed_hash}")
    print(f"POW_INTEGER_HEX={arith_uint256_value_from_digest(result.c3_second_sha256):064x}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
