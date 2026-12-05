# Crypto Reference Test Report — 2026-12-05

## Execution record

- **Experiment ID:** ARAKR-CRYPTO-KECCAK-001
- **Execution date:** 2026-12-05
- **Status:** EXECUTED — post-correction local test suite passed
- **Claim type:** EXECUTED_TEST
- **Runtime:** Python 3.13.5 (GCC 14.2.0)
- **Platform:** Linux 6.18.64 x86_64, glibc 2.41
- **OpenSSL reported by Python ssl module:** 3.5.5 (27 Jan 2026)
- **Command:** `python -m unittest -v`
- **Crypto tests:** 10 passed, 0 failed
- **Dependencies:** Python standard library only

## Source-of-test provenance

After GitHub upload, the source and test files were fetched back from branch `research/crypto-shake256-tuplehash-r1` and materialized into a local test directory.

The following Git blob SHA-1 identifiers were checked against locally materialized files using `git hash-object`; the values match the GitHub-returned blob identifiers:

| File | Git blob SHA |
|---|---|
| `04_IMPLEMENTATIONS/Python/keccak_ref.py` | `5a10de99bdb34583fc826dc22f6516d0d95a39d2` |
| `05_VALIDATION/test_keccak_ref.py` | `04157125858efc81cb22d6dc04169eeed5e2e25c` |

This establishes that the local test run used byte-identical copies of the corrected GitHub source and test files.

## Defect found and corrected during read-back

The first uploaded GitHub revision contained an incorrect 16th Keccak-f[1600] round constant:

- Incorrect uploaded value: `0x8000000080008003`
- Correct value: `0x8000000000008003`

A strict comparison of the GitHub-read-back source with the locally tested working copy exposed this mismatch. The incorrect GitHub source failed three reference checks when executed locally: the SHAKE256 empty-message known-answer test, the SHAKE256 comparison against `hashlib`, and the NIST TupleHash256 sample #4.

The constant was corrected on the research branch in commit:

`d69b94b93f132eb40b96e6cd193c20e190e566ad`

The corrected file's GitHub content SHA is `5a10de99bdb34583fc826dc22f6516d0d95a39d2`, identical to the hash of the corrected local source.

The earlier pre-correction statement that the uploaded revision passed was inaccurate. The passing result below applies only to the corrected source revision.

## Tests executed against corrected GitHub-read-back source

1. `left_encode` / `right_encode` examples.
2. `encode_string`.
3. `bytepad` alignment for the 136-byte cSHAKE256 rate.
4. SHAKE256 empty-message NIST known-answer vector, 512 bits.
5. SHAKE256 1024-bit output compared byte-for-byte with Python `hashlib.shake_256`.
6. SHAKE256 output-prefix property.
7. NIST SP 800-185 TupleHash256 Sample #4, 512-bit output.
8. Tuple-boundary separation: (`abc`, `d`) versus (`ab`, `cd`).
9. ARAKR customization string and 1024-bit / 128-byte output length and deterministic repeat.
10. Rejection of non-byte-aligned output in the byte-oriented API.

**Result:** `Ran 10 tests ... OK`.

## Integrated local test run

The corrected crypto files and the GI recurrence probe files were then combined in a local test directory. All four Python implementation/test files were checked against their corresponding GitHub blob identifiers before execution.

Command:

```bash
PYTHONPATH=. python -m unittest -v
```

**Result:** 15 tests ran, 15 passed, 0 failed (10 crypto + 5 GI synthetic recurrence probes).

This was a local run over byte-identical files fetched from two GitHub development branches. It was not a GitHub Actions run.

## Limitations

- No independent third-party TupleHash library was available in the local environment.
- SHAKE256 cross-check through `hashlib` is a second API path but may share an underlying cryptographic provider; it is not claimed as independent implementation verification.
- The ARAKR 1024-bit TupleHash candidate is checked for output length and determinism only, not against an independently computed expected digest.
- The Python reference code is not constant-time, has not been independently reviewed, and is not suitable for production use.
- No CPU benchmark was run.
- GitHub Actions status must be checked separately.

## Archive references

- Source: `04_IMPLEMENTATIONS/Python/keccak_ref.py`
- Tests: `05_VALIDATION/test_keccak_ref.py`
- Design note: `02_CRYPTOGRAPHY/TupleHash/TUPLEHASH_R1_RESEARCH_NOTE.md`
- Correction commit: `d69b94b93f132eb40b96e6cd193c20e190e566ad`
