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
## CPU timing probe

- RDTSCP probe implementation: ADDED in `04_IMPLEMENTATIONS/Cpp/cpu_timing_probe.cpp`.
- Build and CSV-structure smoke test: workflow added at `.github/workflows/cpu-timing-probe-smoke.yml`.
- Local smoke test (container host, AMD EPYC 9V74): COMPILED / EXECUTED for 5 samples; CSV structure validated.
- GitHub Actions Linux/GCC smoke test (run 47579192000): COMPILED / EXECUTED for 32 samples; CSV structure validation passed; artifact `cpu-timing-probe-smoke` uploaded.
- GitHub Actions Windows/MSVC x64 check (run 47579192000): COMPILED; `--help` CLI smoke passed. No Windows hardware timing samples were collected.
- CPU timing jitter entropy estimate: NOT PERFORMED.
- NIST SP 800-90B source assessment: NOT PERFORMED for ARAKR.
- Cryptographic RNG/key generation: NOT IMPLEMENTED.

The probe records raw RDTSCP timestamp deltas around a deterministic memory-access workload. It does not measure live core frequency, direct PLL phase noise, or cryptographic entropy. A successful smoke test verifies only compilation, execution, and output structure.
