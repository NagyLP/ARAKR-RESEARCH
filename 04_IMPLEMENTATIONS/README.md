# Implementations

This directory is reserved for reference and experimental code.

## Language layout

- `Cpp/` — native reference implementations.
- `Python/` — independent or analysis implementations.
- `JavaScript/` — experimental implementations; use BigInt or byte-wise exact comparison for 256-bit integer operations, never IEEE-754 Number.
- `Reference/` — pinned external source snapshots or minimal reference adapters, subject to licensing and provenance.

## Current index

- CPU timing instrumentation: `Cpp/cpu_timing_probe.cpp`; usage and limits in `Cpp/CPU_TIMING_PROBE_README.md`.
- CPU timing CSV validation and descriptive statistics: `../05_VALIDATION/validate_cpu_timing_probe.py` and `../05_VALIDATION/analyze_cpu_timing_probe.py`.
- Keccak-f[1600], SHAKE256 and TupleHash256 research reference: `Python/keccak_ref.py`.
- GI recurrence probe: `Python/gi_recurrence_probe.py`.
- SHA-02 Genesis and 192-round reference tooling: the `Python/` and `Cpp/` SHA-02 files; see the matching reports in `../05_VALIDATION/`.

## Rules

- Every implementation must identify its specification and version.
- Keep production/reference code separate from experiments.
- Record dependencies and compiler/interpreter versions.
- Tests must have deterministic vectors where possible.
- Do not claim execution or correctness from code inspection alone.
- Cryptographic implementations must use standard, vetted libraries for standard algorithms; custom cryptography remains research-only.
- Measurement analysis must preserve raw input and metadata, identify the exact run configuration, and clearly separate descriptive statistics from entropy assessment.
