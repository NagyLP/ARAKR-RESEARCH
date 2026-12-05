# Crypto Reference Test Report — 2026-12-05

## Execution record

- **Experiment ID:** ARAKR-CRYPTO-KECCAK-001
- **Execution timestamp:** 2026-12-05 20:06:35 Europe/Budapest (UTC+01:00)
- **Status:** EXECUTED — local tests passed
- **Claim type:** EXECUTED_TEST
- **Source commit:** local working copy created from GitHub MASTER-R1; repository write is proposed on branch `research/crypto-shake256-tuplehash-r1`
- **Runtime:** Python 3.13.5, GCC 14.2.0
- **Platform:** Linux 6.18.64 x86_64, glibc 2.41
- **OpenSSL:** 3.5.5 (27 Jan 2026), as reported by Python ssl module
- **Command:** `python -m unittest -v`
- **Crypto tests:** 10 passed, 0 failed
- **Dependencies:** Python standard library only
- **Implementation:** transparent Python Keccak reference; not constant-time

## Tests

1. left_encode / right_encode examples.
2. encode_string.
3. bytepad width and alignment for TupleHash256 rate.
4. SHAKE256 empty-message known-answer vector, 512 bits.
5. SHAKE256 1024-bit output compared byte-for-byte with `hashlib.shake_256`.
6. SHAKE256 output-prefix property.
7. NIST SP 800-185 TupleHash256 sample #4, 512-bit output.
8. Tuple boundary distinction: (`abc`, `d`) != (`ab`, `cd`).
9. ARAKR customization string and 1024-bit output length / deterministic repeat.
10. Reject non-byte-aligned output in the byte-oriented reference API.

## Result

`Ran 10 tests ... OK`

The NIST TupleHash256 sample #4 matched the published expected output. SHAKE256 matched the known-answer vector and the Python standard-library implementation for the recorded input.

## Limitations

- No independent third-party TupleHash library was available in the local environment.
- SHAKE256 cross-check through `hashlib` is a second API path but may share an underlying cryptographic provider; it is not claimed as independent implementation verification.
- The 1024-bit ARAKR candidate output is checked for length and determinism only, not against an independently computed expected digest.
- The Python reference code is not suitable for production use.
- No CPU benchmark was run.
- No GitHub Actions run had been observed when this report was written.

## Archive references

- Source: `04_IMPLEMENTATIONS/Python/keccak_ref.py`
- Tests: `05_VALIDATION/test_keccak_ref.py`
- Design note: `02_CRYPTOGRAPHY/TupleHash/TUPLEHASH_R1_RESEARCH_NOTE.md`
