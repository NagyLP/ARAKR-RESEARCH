# Research Proposals

This directory contains designs and hypotheses that have not yet been accepted as final architecture.

## Proposal status

### Mathematical / state-model proposals
- GI stabilized dynamics: PROPOSED; requires complete source equations, unit definitions, bounded state space and stability analysis.
- Original GI full-system closure: INCOMPLETE; recover `gamma(t)`, operational H9, units, time indexing and full state dependencies before claiming a closed model.

### Cryptography proposals
- GI-SHA-1024 using SHAKE256: PROPOSED; canonical serialization and test vectors required.
- GI structured hashing using TupleHash256: PROPOSED; tuple schema and library/API version required.
- GI-WIDEPIPE-1024: HYPOTHESIS; 2048-bit internal state / 1024-bit output target only; no complete primitive specification or security proof.
- GI-ULTRAPIPE: LONG-TERM CONCEPT; 4096-bit state / 2048-bit output target only; not specified.
- AI-generated public cryptographic parameters: RESEARCH DIRECTION; no fixed candidate set, accepted parameters or independent cryptanalysis.

### Hardware-source proposals
- CPU execution-time jitter: instrumentation and descriptive analysis implemented; no ARAKR entropy assessment.
- Direct oscillator / PLL phase-noise research: separate physical-source hypothesis; no calibrated phase-noise measurement.

### General reconstruction / identifiability proposals
- General Reconstruction and Identifiability Analyzer (ARAKR-PROP-IDENT-001): PROPOSED, NOT IMPLEMENTED. Defines the complete preimage fiber, property-wise uniqueness, SAT ambiguity witnesses, and exact CL-007 residual-map application. It explicitly distinguishes candidate reconstruction from full identifiability and preserves UNKNOWN when a solver cannot decide.

### AI integrity and architecture proposals
- AI model-weight integrity fingerprint: DESIGN ONLY; canonicalization requirements documented, but no frozen schema, parser or real checkpoint fingerprint.
- Integrated AI–GI–CRYPTO architecture: PROPOSED; layer responsibilities documented, but no versioned interfaces or end-to-end implementation.

Detailed status, dependencies and recommended sequence: [ARAKR Research Roadmap R1](ARAKR_RESEARCH_ROADMAP_R1.md).

## Acceptance

A proposal may be promoted only through a documented review. Final architecture acceptance remains the Kapitány's decision.

- GI dimensional closure / NORMALIZED_VARIANT_R1 (ARAKR-PROP-DIM-001): APPROVED by Kapitány
  2026-12-08; research operationalization registered (spec + probe + 14 tests); original-source
  reconstruction, gamma(t) recovery and stabilization remain open.

### CL-007 exact residual and 2-adic search support

- Fixed-target r=3 reduced residual alternate-preimage query: PREREGISTERED / IMPLEMENTED ON BRANCH / EXECUTION PENDING. It solves one fixed target using the exact r=3 elimination map in 96 symbolic bits. No general r=3 injectivity claim is made.
- 2-adic scalar linear elimination: SPECIFIED / IMPLEMENTED / EXECUTED_PASS for scalar congruence and diagonal-kernel helper tests (run #49190652514). The current helper consumes an already diagonalized matrix form; it does not compute a general Smith normal form.
- Full bit-level tensor-network expansion and contraction remain future work; the SHA-256d graph R1 is only operation-level.
