# ARAKR Research Status

**Baseline:** MASTER-R1, 2026-12-04
**Repository state:** initialized on the public master branch

## Priority order

| Priority | Workstream | Initial status |
|---|---|---|
| P0 | Repository infrastructure and reproducible archive | README committed; structured records now being established |
| P1 | GI original model and stability analysis | Baseline equations recorded; stability not established |
| P2 | GI-SHA-1024 / SHA-02 validation | Partial documentation; native C++ and independent validation pending |
| P3 | AI model parameter integrity | Research direction only; canonical serialization and fingerprints require specification |
| P4 | GI Wide-Pipe constructions | Proposed concepts; construction/security proofs absent |
| P5 | Native validation | Pending |

## Explicit phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agents: require explicit authorization from the Kapitány.

## SHA-02 evidence status

- Source audit: partially documented.
- Mathematical model: documented in the handover.
- Native C++ validation: pending.
- Independent implementation: pending.
- 192-round record: not archived.
- Prior JavaScript test references are historical reports, not a fresh SHA-02-R8 execution.

## Immediate next actions

1. Preserve MASTER-R1 as an immutable versioned baseline.
2. Archive the complete original GI equations without silently repairing missing or damaged expressions.
3. Define reproducible SHA-02 C++ validation and independent implementation plans.
4. Specify canonical GI-state serialization before digest implementation.
5. Separate proposed Wide-Pipe designs from validated cryptographic constructions.

## Evidence discipline

A task is not complete merely because a specification or source file exists. Tests require execution records; independent verification requires a distinct implementation or reviewer and traceable evidence.