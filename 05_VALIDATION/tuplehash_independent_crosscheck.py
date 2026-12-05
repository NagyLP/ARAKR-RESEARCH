"""Independent TupleHash256/SHAKE256 cross-check with pinned PyCryptodome.

This is a research validation harness. It does not claim CAVP validation.
"""
from __future__ import annotations

import Crypto
from Crypto.Hash import SHAKE256, TupleHash256

from keccak_ref import shake256, tuplehash256


PYCRYPTODOME_VERSION = "4.7.0"

SHAKE256_EMPTY_512 = bytes.fromhex(
    "46b9dd2b0ba88d13233b3feb743eeb243fcd52ea62b81b82"
    "b50c27646ed5762fd75dc4ddd8c0f200cb05019d67b592f6"
    "fc821c49479ab48640292eacb3b7c4be"
)
SHAKE256_ABC_256 = bytes.fromhex(
    "483366601360a8771c6863080cc4114d8db44530f8f1e1ee"
    "4f94ea37e78b5739"
)
TUPLEHASH256_NIST_SAMPLE_4 = bytes.fromhex(
    "CFB7058CACA5E668F81A12A20A2195CE"
    "97A925F1DBA3E7449A56F82201EC6073"
    "11AC2696B1AB5EA2352DF1423BDE7BD4"
    "BB78C9AED1A853C78672F9EB23BBE194"
)


def check(label: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(f"FAIL: {label}")
    print(f"PASS: {label}")


def pycryptodome_tuplehash(items: tuple[bytes, ...], output_bits: int, custom: bytes) -> bytes:
    digest = TupleHash256.new(digest_bits=output_bits, custom=custom)
    for item in items:
        digest.update(item)
    return digest.digest()


def main() -> None:
    print(f"PYCRYPTODOME_VERSION={Crypto.__version__}")
    check("pinned PyCryptodome version", Crypto.__version__ == PYCRYPTODOME_VERSION)

    shake_vectors = (
        ("NIST SHAKE256 empty-message, 512-bit KAT", b"", 64, SHAKE256_EMPTY_512),
        ("SHAKE256 abc, 256-bit known-answer vector", b"abc", 32, SHAKE256_ABC_256),
    )
    for label, message, output_bytes, expected in shake_vectors:
        external = SHAKE256.new(data=message).read(output_bytes)
        local = shake256(message, output_bytes)
        check(f"{label}: PyCryptodome", external == expected)
        check(f"{label}: ARAKR reference", local == expected)
        check(f"{label}: independent agreement", local == external)

    sample_items = (bytes.fromhex("000102"), bytes.fromhex("101112131415"))
    external_sample = pycryptodome_tuplehash(sample_items, 512, b"")
    local_sample = tuplehash256(sample_items, 512, b"")
    check("NIST TupleHash256 Sample #4: PyCryptodome known answer",
          external_sample == TUPLEHASH256_NIST_SAMPLE_4)
    check("NIST TupleHash256 Sample #4: ARAKR known answer",
          local_sample == TUPLEHASH256_NIST_SAMPLE_4)
    check("NIST TupleHash256 Sample #4: independent agreement",
          local_sample == external_sample)

    # Additional cross-checks for tuple boundaries, customization and rate edges.
    boundary_vectors = (
        ("empty tuple", tuple(), b"", 512),
        ("one empty element", (b"",), b"", 512),
        ("135-byte element", (bytes(range(135)),), b"ARAKR-PyCryptodome-check", 512),
        ("136-byte element", (bytes(range(136)),), b"ARAKR-PyCryptodome-check", 512),
        ("137-byte element", (bytes(range(137)),), b"ARAKR-PyCryptodome-check", 512),
        ("tuple boundary", (b"abc", b"d"), b"custom-v1", 512),
        ("different tuple boundary", (b"ab", b"cd"), b"custom-v1", 512),
    )
    for label, items, custom, output_bits in boundary_vectors:
        external = pycryptodome_tuplehash(items, output_bits, custom)
        local = tuplehash256(items, output_bits, custom)
        check(f"TupleHash256 {label}: independent agreement", local == external)

    check("tuple boundaries produce distinct digest",
          tuplehash256((b"abc", b"d"), 512, b"custom-v1")
          != tuplehash256((b"ab", b"cd"), 512, b"custom-v1"))

    print("RESULT=PASS")


if __name__ == "__main__":
    main()
