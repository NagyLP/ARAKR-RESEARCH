# Cryptography Research

## Existing reference archive

- [SHA-02 Bitcoin Genesis baseline](../research/cryptography/SHA02_GENESIS_BASELINE.md)

## Workstreams

### SHA-02: Bitcoin Core v27.0

Pinned source commit: `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.

Primary source repository: https://github.com/bitcoin/bitcoin

**Current status (2026-12-07):**
- Genesis header serialization, SHA-256d, displayed hash byte order and PoW integer interpretation are source-traced.
- Python reference reproduces C1/C2/C3 and the displayed Genesis hash.
- Native C++ integration executes the pinned Core `CBlockHeader::GetHash()`, `HashWriter`, `CSHA256`, compact-target decoding and `CheckProofOfWork()` paths.
- A deterministic 192-round reconstruction is archived and cross-checked against C++; it is not claimed to be recovery of the original historic R8 record.
- Remaining: independent source audit [Issue #7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7), authentic R8 provenance, and C1 from Core's private internal state. The full Bitcoin Core node is not built.

### SHAKE256

Normative source: NIST FIPS 202 — https://csrc.nist.gov/pubs/fips/202/final

The Python reference has tested SHAKE256 known-answer vectors and relevant padding/rate boundaries. The 1024-bit requested output is 128 bytes; output length must not be described as 1024-bit collision security. Generic collision work is bounded by the 256-bit birthday level for SHAKE256.

### TupleHash / cSHAKE

Normative source: NIST SP 800-185 — https://csrc.nist.gov/pubs/sp/800/185/final

Candidate domain string: `ARAKR-GI-STATE-DIGEST-1024-V1`.

The reference covers TupleHash256 sample vectors, tuple boundaries, empty inputs, customization and tested rate boundaries. PyCryptodome 4.7.0 independently agrees for the recorded vectors and cases. Full Keccak-f[1600], absorption/padding/suffix/XOF and encoding audit remains open in [Issue #4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4). The Python reference is research code, not constant-time or production-ready.

Structured inputs require unambiguous tuple encoding and canonical binary serialization. The concrete library API must be pinned to a named implementation and version.

### CPU timing-jitter research

The RDTSCP probe and CSV validator measure and structurally validate elapsed TSC ticks around a deterministic workload. A descriptive JSON analyzer is being added on branch `research/cpu-timing-analysis-r1`. Its outputs do not establish randomness or min-entropy. See [CPU timing-jitter research](CPU_CLOCK_JITTER_ENTROPY_RESEARCH_R1.md) and [validation status](../05_VALIDATION/README.md).

### GI-WIDEPIPE-1024

Research target only: 2048-bit internal state and 1024-bit output. No complete construction or security proof is currently archived. The internal state width does not, by itself, establish 512-bit collision resistance.

### GI-ULTRAPIPE

Long-term concept only: 4096-bit state and 2048-bit output. Not a specified or implemented construction.

## Security rule

Do not call a custom construction secure without a complete specification, a threat model, cryptanalytic analysis, and independent expert review.
