# ARAKR Research

**Project:** Adaptív Rezonancia Alapú Komplex Rendszermodell
**Repository:** NagyLP/ARAKR-RESEARCH
**Governance baseline:** MASTER-R1 (2026-12-04)
**Project lead:** Kapitány
**Research assistant:** Elsőtiszt

## Purpose

This repository is the public, version-controlled research archive for ARAKR. It separates source-backed facts, mathematical derivations, executed tests, independently verified results, hypotheses, proposed architectures, and open questions.

## Research areas

1. Gazdasági Intimitás (GI): dynamic mathematical model and stability analysis.
2. Cryptography: SHA-256d, SHAKE256, TupleHash, proposed wide-pipe constructions, and CPU timing-jitter entropy research (not yet implemented for ARAKR).
3. AI model parameters: canonical serialization, integrity fingerprints, and independently testable hypotheses.
4. Engineering and validation: C++, Python, JavaScript, CPU/microarchitecture, ISA, benchmarks, reproducible experiments, and multi-agent review.

## Governance and phase locks

The following controls are reserved to the Kapitány:
- Opening or closing a research phase.
- Authorizing SHA-03.
- Authorizing ARAKR training.
- Authorizing new agents.
- Accepting a final architecture.

**SHA-03: LOCKED.**
**ARAKR training: LOCKED.**

No document or test in this repository may imply that either lock has been lifted without an explicit decision by the Kapitány.

## Evidence labels

Every substantive claim must be classified as one of:
- SOURCE_FACT — supported directly by an identified source or source code.
- DERIVATION — mathematical result with reproducible steps.
- EXECUTED_TEST — actually run, with environment and output recorded.
- INDEPENDENTLY_VERIFIED — checked by an independent implementation or reviewer.
- HYPOTHESIS — proposed but not established.
- PROPOSED_ARCHITECTURE — design proposal, not validated.
- OPEN_QUESTION — not yet investigated or unresolved.

Never report a test, commit, upload, or independent verification as completed unless its evidence is archived.

## Baseline references

### SHA-02 Genesis

- Bitcoin Core v27.0 commit: d82283950f5ff3b2116e705f931c6e89e5fdd0be
- C1 MIDSTATE: bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b
- C2: af42031e805ff493a07341e2f74ff58149d22ab9ba19f61343e2c86c71c5d66d
- C3: 6fe28c0ab6f1b372c1a6a246ae63f74f931e8365e15a089c68d6190000000000
- Displayed genesis hash: 000000000019d6689c085ae165831e934ff763ae46a2a6c172b3f1b60a8ce26f

These reference values are immutable baseline data. Any validation must preserve them exactly.

### SHA-02 validation status at handover

- Source audit: partially documented.
- Mathematical model: documented.
- Native C++ validation: pending.
- Independent implementation: pending.
- 192-round record: not yet archived.

Previously reported JavaScript tests are historical reports, not a new SHA-02-R8 execution.

## Initial GI model baseline

- GI_original(t) = Y_discretionary(t) / Capital_total(t)
- K(t) = 0.42E(t) + 0.31I(t) + 0.27D(t)
- R(t) = K(t)^gamma(t) — the complete gamma definition is unresolved in the handover and must not be guessed.
- R_macro(t) = alpha E(t) + beta I(t) + delta D(t)
- Luck(t) = integral_0^t R_macro(tau) O(tau) d tau

Stability is not established. Under positive parameters, the I/D branches may grow without bound. Later operationalizations must be kept distinct from this original model.

## Cryptographic design notes

- SHAKE256: 1600-bit Keccak state, 1088-bit rate, 512-bit capacity. A 1024-bit output is 128 bytes / 256 hexadecimal characters. Digest length is not equivalent to security strength; generic collision security is bounded by the 256-bit birthday limit.
- TupleHash256 / cSHAKE (NIST SP 800-185) is a candidate for structured GI state hashing. Canonical binary serialization and the domain string ARAKR-GI-STATE-DIGEST-1024-V1 are part of the proposed design.
- GI-WIDEPIPE-1024: theoretical target of a 2048-bit state and 1024-bit output; construction and security arguments are not yet specified.
- GI-ULTRAPIPE: longer-term research concept targeting a 4096-bit state and 2048-bit output; not yet specified.
- A larger internal state alone does not establish a corresponding collision-security level.

## Experiment record requirements

Each experiment must record:
1. Experiment ID and timestamp.
2. Source-code version / commit.
3. Runtime environment, compiler, hardware, and relevant ISA.
4. Parameters and exact input.
5. Expected result and actual result.
6. Deviations and anomalies.
7. Evidence classification and status.
8. Independent verification status.
9. Archive location and reproducibility instructions.

## Working principles

Data → Patterns → Model → Test → Critique → Refinement → New model

Prefer falsifiable claims, reproducible experiments, explicit uncertainty, and independent validation. Preserve original definitions and reference values; record revisions as new versions rather than silently overwriting the baseline.

## Initial implementation status

This README records the MASTER-R1 handover baseline. It does not claim that pending tests have been executed or that any cryptographic construction has been validated.
