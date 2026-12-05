# Cryptography Research

## Existing reference archive

- [SHA-02 Bitcoin Genesis baseline](../research/cryptography/SHA02_GENESIS_BASELINE.md)

## Workstreams

### SHA-02: Bitcoin Core v27.0

Pinned source commit:

`d82283950f5ff3b2116e705f931c6e89e5fdd0be`

Primary source repository: https://github.com/bitcoin/bitcoin

Required outcome: reproducible native C++ validation, independent implementation, and an archived 192-round record. The previously reported JavaScript tests are historical reports, not a new execution.

### SHAKE256

Normative source: NIST FIPS 202 — https://csrc.nist.gov/pubs/fips/202/final

Target use: variable-length digest output. A 1024-bit output is 128 bytes. Output length must not be described as 1024-bit collision security; generic collision search is bounded by the 256-bit birthday level for SHAKE256.

### TupleHash / cSHAKE

Normative source: NIST SP 800-185 — https://csrc.nist.gov/pubs/sp/800/185/final

Candidate domain string: `ARAKR-GI-STATE-DIGEST-1024-V1`.

Structured inputs require unambiguous tuple encoding and canonical binary serialization. The concrete library API must be pinned to a named implementation and version.

### GI-WIDEPIPE-1024

Research target only: 2048-bit internal state and 1024-bit output. No complete construction or security proof is currently archived. The internal state width does not, by itself, establish 512-bit collision resistance.

### GI-ULTRAPIPE

Long-term concept only: 4096-bit state and 2048-bit output. Not a specified or implemented construction.

## Security rule

Do not call a custom construction secure without a complete specification, a threat model, cryptanalytic analysis, and independent expert review.
