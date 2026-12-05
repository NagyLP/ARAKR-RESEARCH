# GI-SHA-1024: SHAKE256 / TupleHash256 Implementation Note

**Status:** RESEARCH PROTOTYPE / NOT PRODUCTION CRYPTOGRAPHY  
**Research date:** 2026-12-05  
**Normative baseline:** NIST FIPS 202 (final); NIST SP 800-185 (final, 2016).  
**Revision watch:** NIST SP 800-185 Rev. 1 Initial Public Draft, published 2026-10-08; public comments close 2026-12-07.

## 1. Decision under test

For a structured GI state, the preferred standards-based candidate is fixed-length `TupleHash256(X, L=1024, S)`, with the customization string:

`ARAKR-GI-STATE-DIGEST-1024-V1`

The 1024-bit output is exactly 128 bytes / 256 hexadecimal characters.

TupleHash is designed to hash a sequence of input strings unambiguously. This is useful for distinguishing tuples such as (`abc`, `d`) from (`ab`, `cd`), even when their raw concatenations are identical. TupleHash does not itself define ARAKR's business-state schema or canonical numerical encoding; that remains a separate requirement.

## 2. Current standards status on 2026-12-05

- **FIPS 202:** final SHA-3 standard defining SHAKE128 and SHAKE256.
- **SP 800-185:** final 2016 recommendation defining cSHAKE, KMAC, TupleHash, and ParallelHash.
- **SP 800-185 Rev. 1:** an initial public draft was published on 2026-10-08, with comments due 2026-12-07. The draft adds streaming XOF interfaces. NIST's note to reviewers says the single-call interfaces remain equivalent to the previous version. For this fixed 1024-bit output prototype, the finalized SP 800-185 single-call TupleHash256 definition is the baseline; the draft is monitored but is not treated as final.

Official references:
- FIPS 202: https://csrc.nist.gov/pubs/fips/202/final
- SP 800-185 final: https://csrc.nist.gov/pubs/sp/800/185/final
- SP 800-185 Rev. 1 initial public draft: https://csrc.nist.gov/pubs/sp/800/185/r1/ipd
- NIST announcement (2026-10-08): https://www.nist.gov/news-events/news/2026/10/sha-3-derived-functions-draft-revision-of-sp-800-185-available-public-comment
- NIST TupleHash sample vectors: https://csrc.nist.gov/csrc/media/projects/cryptographic-standards-and-guidelines/documents/examples/tuplehash_samples.pdf

## 3. Parameters and security interpretation

SHAKE256 / TupleHash256 use the Keccak-f[1600] state with a 1088-bit rate and 512-bit capacity. A 1024-bit output is a requested output length, not a claim of 1024-bit collision resistance.

TupleHash256 is the 256-bit security-strength variant. Increasing L from 512 to 1024 output bits does not raise its security strength to 512 bits. The generic collision bound remains at the 256-bit level. The output width and the security strength must remain separate metadata fields in all reports.

## 4. TupleHash256 construction details

For a tuple X of byte strings, fixed output length L in bits, and customization S:

1. Each tuple element is encoded as `left_encode(bit_length(element)) || element`.
2. The encoded tuple elements are concatenated in their defined order.
3. `right_encode(L)` is appended.
4. cSHAKE256 is invoked with function-name string `TupleHash` and customization S.

The NIST sample #4 test vector uses:
- X[0] = `00 01 02`
- X[1] = `10 11 12 13 14 15`
- L = 512 bits
- S = empty
- Expected output:
  `CFB7058CACA5E668F81A12A20A2195CE97A925F1DBA3E7449A56F82201EC607311AC2696B1AB5EA2352DF1423BDE7BD4BB78C9AED1A853C78672F9EB23BBE194`

The repository's test suite checks this published vector.

Important distinction: `TupleHash256(X, L, S)` is a fixed-output-length function and encodes L into its input. If an extendable-output variant is required, NIST defines TupleHashXOF256 separately using `right_encode(0)`; do not assume that changing L in fixed-length TupleHash preserves a prefix.

## 5. Prototype implementation

`04_IMPLEMENTATIONS/Python/keccak_ref.py` is a compact, transparent reference implementation of Keccak-f[1600], SHAKE256, and fixed-length TupleHash256. It exists for mathematical inspection and test-vector work.

It is **not** a production cryptographic implementation:
- Python is not constant-time.
- The code has not been independently reviewed.
- It has not been audited for side channels or fault resistance.
- Production use should select a maintained, vetted cryptographic library with an explicit version and test-vector verification.

## 6. Canonical GI serialization is still an open design task

TupleHash protects tuple-element boundaries. It does not choose the canonical representation of a GI record.

Before any GI digest becomes a stable interchange format, define:
- schema identifier and version;
- fixed field order or canonical ordering rule;
- field names / identifiers and type tags;
- exact integer widths and byte order;
- text encoding and Unicode normalization;
- exact representation of decimal and floating-point values;
- handling of NaN, infinities, signed zero, missing fields, and nulls;
- timestamps, timezone normalization, and time precision;
- unknown fields and schema evolution;
- whether model metadata, source evidence, and provenance are inside or outside the hashed tuple.

No arbitrary record schema is silently adopted in this note.

## 7. Local test status

The following local tests passed on 2026-12-05:
- SHAKE256 empty-message 512-bit known-answer vector.
- SHAKE256 1024-bit output cross-check against Python's `hashlib.shake_256`.
- SHAKE256 output-prefix property.
- NIST SP 800-185 TupleHash256 sample #4, including customization/domain setup with empty S.
- Tuple-boundary separation check.
- ARAKR candidate customization string, 1024-bit / 128-byte output length and determinism.
- Encoding and input-validation checks.

These results establish local reference-code consistency for the listed tests. They do not establish independent implementation verification or production security.


## 8. Comparison with Bitcoin SHA-256d

This comparison concerns generic security-strength bounds, not measured performance or a claim that one implementation is safer in every respect.

| Construction | Output | Generic collision strength | Generic preimage strength |
|---|---:|---:|---:|
| Bitcoin SHA-256d | 256 bits | about 128 bits (256-bit birthday bound) | about 256 bits under the ideal-hash model |
| SHAKE256 with d = 1024 | 1024 bits | 256 bits | up to 256 bits |
| TupleHash256 with L = 1024 | 1024 bits | 256 bits | up to 256 bits |

NIST FIPS 202 gives SHAKE256 collision strength as min(d/2, 256) and preimage strength at least min(d, 256). For d = 1024, both reach the 256-bit ceiling. NIST SP 800-185 defines TupleHash256 at 256-bit security strength and discusses the dependence of collision/preimage work on the output length. At L = 1024, the generic work factors reach the same 256-bit ceiling.

NIST's hash-strength table lists SHA-256 (128-bit collision, 256-bit preimage); it does not separately list Bitcoin's SHA-256d composition. SHA-256d still returns 256 bits, so its generic birthday collision ceiling is about 128 bits. Applying SHA-256 twice does not double the digest length or the generic birthday bound.

**Qualified conclusion:** TupleHash256-1024 has a higher standardized generic collision-security target than a 256-bit SHA-256d result (256 vs. about 128 bits). Its generic preimage ceiling remains 256 bits, so this is not a blanket improvement in every security property.

TupleHash also hashes structured tuples without trivial boundary ambiguity. This is useful for model/GI records, but a canonical serialization schema is still required. A correctly defined canonical serialization can also be hashed by SHA-256d without tuple-boundary ambiguity.

A digest by itself does not authenticate the publisher of a model or manifest. Where authenticity is required, bind the digest to a separately verified digital signature or keyed authentication mechanism.

Official source equations and caveats are recorded in NIST FIPS 202, Appendix A / Table 4, and NIST SP 800-185, Sections 5 and 8. The 1024-bit output does not imply 512-bit security; TupleHash256 remains the 256-bit-strength variant.
