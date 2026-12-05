# Implementations

This directory is reserved for reference and experimental code.

## Language layout

- `Cpp/` — native reference implementations.
- `Python/` — independent or analysis implementations.
- `JavaScript/` — experimental implementations; use BigInt or byte-wise exact comparison for 256-bit integer operations, never IEEE-754 Number.
- `Reference/` — pinned external source snapshots or minimal reference adapters, subject to licensing and provenance.

## Rules

- Every implementation must identify its specification and version.
- Keep production/reference code separate from experiments.
- Record dependencies and compiler/interpreter versions.
- Tests must have deterministic vectors where possible.
- Do not claim execution or correctness from code inspection alone.
- Cryptographic implementations must use standard, vetted libraries for standard algorithms; custom cryptography remains research-only.
