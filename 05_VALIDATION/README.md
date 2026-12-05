# Validation

## Evidence labels

- `PLANNED` — scheduled or specified, not implemented.
- `THEORETICAL` — result derived mathematically, with derivation archived.
- `IMPLEMENTED` — code exists; no execution implied.
- `EXECUTED` — test or experiment actually ran and output is archived.
- `VERIFIED` — result checked against an authoritative oracle or test vector.
- `INDEPENDENTLY_VERIFIED` — separate implementation or independent reviewer reproduced the result.
- `REJECTED` — claim or implementation failed defined acceptance criteria.

## Validation gates

1. Specification and test oracle fixed.
2. Inputs and environment pinned.
3. Implementation compiled or invoked.
4. Exact command and exit status archived.
5. Output compared with expected output.
6. Independent implementation/reviewer used where required.
7. Discrepancies recorded, never silently overwritten.

## Current baseline

SHA-02 native C++ validation: PLANNED / NOT EXECUTED.  
SHA-02 independent implementation: PLANNED / NOT EXECUTED.  
SHAKE256/ TupleHash test vectors: NOT ARCHIVED.  
GI synthetic stability tests: NOT RUN.  
AI model fingerprint tests: NOT RUN.
