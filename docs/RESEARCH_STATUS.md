# ARAKR Research Status

**Governance baseline:** MASTER-R1, 2026-12-04  
**Audit snapshot:** 2026-12-05 (Europe/Budapest)  
**Repository visibility:** PUBLIC, retained by explicit Kapitány instruction  
**Default branch:** `master`  
**Development branch:** `research/bootstrap-r1`

## Current status

| Priority | Workstream | Current status |
|---|---|---|
| P0 | Repository infrastructure and reproducible archive | Existing five-commit history preserved; initial governance and directory index files added on the development branch; read-back audit pending |
| P1 | GI original model and stability analysis | Original E/I/D recurrence transcribed from MASTER-R1 on the development branch; gamma(t), H9, units, and stability remain unresolved |
| P2 | GI-SHA-1024 / SHA-02 validation | SHA-02 immutable baseline archived; native C++ and independent validation not executed |
| P3 | AI model parameter integrity | Research requirements documented; no canonical serializer or fingerprint implementation |
| P4 | GI Wide-Pipe constructions | Proposal index recorded; no complete primitive or security proof |
| P5 | Native validation and benchmarks | Not executed |

## Explicit phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent creation: requires explicit Kapitány authorization.
- Final architecture acceptance: reserved to the Kapitány.

See `00_COMMAND/PHASE_LOCKS.md`.

## SHA-02 evidence status

- Source audit: partially documented.
- Mathematical model: documented in the MASTER-R1 handover.
- Native C++ validation: NOT EXECUTED.
- Independent implementation: NOT EXECUTED.
- 192-round record: NOT ARCHIVED.
- Historical JavaScript test references are not a fresh SHA-02-R8 execution.

## Immediate next actions

1. Complete GitHub read-back verification of every newly committed project-state and index file.
2. Recover the full original gamma(t) definition and the definition of H9 from the authoritative historical source.
3. Define canonical GI-state serialization, including field schema, numeric encoding, byte order, and domain separation.
4. Pin a named TupleHash256 implementation and version, then construct test vectors.
5. Define SHA-02 native C++ validation against the pinned Bitcoin Core v27.0 commit.
6. Build a separate independent implementation and archive exact output before claiming verification.

## Evidence discipline

A specification is not an implementation. An implementation is not an executed test. An executed test is not independent verification. Every status change must have traceable evidence.
