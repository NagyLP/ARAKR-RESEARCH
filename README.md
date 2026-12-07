# ARAKR Research

**Project:** Adaptív Rezonancia Alapú Komplex Rendszermodell  
**Repository:** NagyLP/ARAKR-RESEARCH  
**Governance baseline:** MASTER-R1 (2026-12-04)  
**Project lead:** Kapitány  
**Research assistant:** Elsőtiszt  
**Status snapshot:** 2026-12-07 (Europe/Budapest)  
**Master baseline before documentation PR #69:** `0d6c9a84d3db949f07f7934fcaea9779b6711f3a` (PR #68 rebase merge; verified 2026-12-07).

---

## 1. Purpose

This repository is the version-controlled research archive for ARAKR. It separates source-backed facts, mathematical derivations, executed tests, independently verified results, hypotheses, proposed architectures, and open questions.

The working method is:

**Data → Patterns → Model → Test → Critique → Refinement → New model**

## 2. Research progress dashboard

The percentages below are **approximate work-package completion estimates** against the currently scoped research objectives. They are not security scores, scientific confidence levels, probability of success, production-readiness measures, or percentages of the entire ARAKR vision.

A work package is more complete when its source basis, specification, implementation, reproducible tests, and independent review are closed. The weights and scopes differ by workstream; do not average this table into a single project percentage.

| Research direction | Estimated progress | Current state | Main remaining gate |
|---|---:|---|---|
| SHA-02 Bitcoin Core / SHA-256d / PoW | **82%** | Native source path, PoW boundaries and Core-internal C1 midstate pass; legacy Genesis trace retained; ISR01 fixed-round inverse and trace schema merged in PR #64; CI trace bundle generated | Independent source audit, historic R8 provenance, independent proof review; CL-007 compression-bijection question remains open |
| SHAKE256 / TupleHash256 | **75%** | Python reference, NIST vectors, tuple-boundary tests, PyCryptodome 4.7.0 cross-check pass | Full Keccak-f audit, complete padding/suffix/XOF review, independent reviewer |
| GI scalar I-branch | **80%** | Exact finite-sum solution and multiplier boundaries derived and regression-tested | Recover full source dependencies and validate the scalar assumptions against the original model |
| GI candidate coupled closure | **65%** | Conditional 4×4 matrix and instability theorem derived; edge cases and proof limits documented | Independent mathematical review and source-backed closure |
| Original GI full-system model | **30%** | Partial source reconciliation, dimensional/state-space audit, recurrence boundaries | Recover complete `gamma(t)`, H9, units, time indexing, state domains, and full-system closure |
| CPU timing-jitter research | **35%** | Source classification, RDTSCP probe, CSV validation, descriptive JSON analysis, metadata/CSV consistency checks and cross-platform smoke tests | Run on target hardware; collect controlled samples; assess source-specific min-entropy and health tests |
| Direct oscillator / PLL phase-noise research | **5%** | Identified as a separate physical-source hypothesis | Hardware access, calibrated reference instrumentation, phase-noise measurements and entropy assessment |
| AI model-weight integrity fingerprint | **20%** | Architecture and canonical-serialization requirements documented; TupleHash primitive exists | Parser, frozen canonical schema, real checkpoint fingerprint, signed provenance and independent parser |
| AI-generated cryptographic parameters | **10%** | Research direction and review criteria documented | Generate a fixed public candidate set; structural testing and independent cryptanalysis |
| GI-WIDEPIPE / GI-ULTRAPIPE | **5%** | Conceptual targets only | Complete public construction, threat model, security proof/analysis and implementation |
| Integrated AI–GI–CRYPTO architecture | **10%** | Layer responsibilities and independence principles documented | Versioned interfaces, data contracts, end-to-end implementation and independent review |
| Shared engineering / CI / validation infrastructure | **82%** | Python, C++ and multi-workflow CI; reproducible vector/integration tests and timing-sample analysis tooling | Broader hardware matrix, external review, coverage of remaining open research claims |

### How to read the percentages

- **82% does not mean production-ready.** SHA-02 now has a native Core-internal C1 readback and executed header/PoW path, but its independent source review and historical R8 provenance remain open.
- **75% does not mean a full cryptographic audit.** TupleHash has independent implementation agreement for the recorded vectors and boundaries; the complete Keccak implementation audit remains open.
- **30% for CPU jitter means the research and instrumentation scaffolding exists.** It does not mean 30% of an entropy proof is established. No ARAKR min-entropy estimate exists yet.
- **20% for AI fingerprinting means design requirements are documented.** No real AI checkpoint has yet been canonically serialized and fingerprinted.
- The GI scalar and candidate-closure percentages do not transfer to the original GI system. The latter remains incompletely specified.

These estimates should be revised when a gate is closed or a result is rejected.

For the five longer-horizon directions—direct oscillator/PLL phase noise, AI model-weight fingerprinting, AI-generated public parameters, GI-WIDEPIPE/ULTRAPIPE and the integrated AI–GI–CRYPTO architecture—see the dedicated [ARAKR Research Roadmap R1](09_RESEARCH_PROPOSALS/ARAKR_RESEARCH_ROADMAP_R1.md). These tracks remain present; their implementation gates are not yet closed.

---

## 3. What is actually completed

### 3.1 SHA-02 — Bitcoin Core v27.0

**Completed / executed:**

- Pinned Bitcoin Core v27.0 source commit: `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.
- Traced Genesis header serialization, double-SHA256, displayed hash byte order and PoW integer interpretation.
- Python reference reproduces the recorded C1, C2, C3 and displayed Genesis hash.
- Native C++ integration invokes the pinned Core `CBlockHeader::GetHash()`, serialization, `HashWriter`, `CSHA256`, `SetCompact()`, `CheckProofOfWork()`, `UintToArith256()` and `ArithToUint256()` paths.
- The PoW harness tests Genesis acceptance, equal/below/above target boundaries, invalid compact targets, overflow and byte/limb conversion.
- A reconstructed 192-round trace is archived and has a C++ cross-check. This is not yet proof of the authentic provenance of the historic R8 record.

**Still open:**

- Independent source-level review requested in [Issue #7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7).
- Authentic provenance/recovery of the original historic 192-round R8 record.
- ISR01 proves only the fixed-W/K single-round and fixed-schedule 64-round working-state bijections. It does not prove complete compression bijectivity in the initial chaining state; CL-007 remains OPEN_NOT_PROVEN.
- The Core-internal C1 readback is now executed and passed in the dedicated test-only workflow; see `05_VALIDATION/SHA02_CORE_C1_MIDSTATE_EXECUTION_REPORT_R1.md`.
- The full Bitcoin Core node is not built or run; the selected pinned translation units and the actual header/PoW path are tested.

Primary files:
- `02_CRYPTOGRAPHY/SHA256d/ROUND_INVERSION_PROOF.md` — fixed-W/K round and schedule proof; CL-007 excluded.
- `02_CRYPTOGRAPHY/SHA256d/TRACE_FORMAT.md` — ISR01-1.0 trace schema.
- `02_CRYPTOGRAPHY/SHA256d/ISR01_CLAIM_REGISTER.csv` — 17-item evidence register.
- `02_CRYPTOGRAPHY/SHA256d/SHA02_SOURCE_AUDIT_BTC_V27.md`
- `05_VALIDATION/SHA02_POW_RUNTIME_EXECUTION_REPORT_2026-12-05.md`
- `05_VALIDATION/SHA02_192_ROUND_TRACE_REPORT_2026-12-05.md`
- `05_VALIDATION/SHA02_192_ROUND_CPP_CROSSCHECK_REPORT_R1.md`
- `05_VALIDATION/SHA02_CORE_C1_MIDSTATE_EXECUTION_REPORT_R1.md`

### 3.2 SHAKE256 / TupleHash256

**Completed / executed:**

- Transparent Python research implementation for Keccak-f[1600], SHAKE256 and fixed-output TupleHash256.
- SHAKE256 known-answer checks include empty-message and `abc` vectors.
- NIST SP 800-185 TupleHash256 Sample #4 reproduced.
- Tuple boundaries such as `("abc","d")` and `("ab","cd")` tested distinctly.
- Empty tuple, empty element, 135/136/137-byte boundary samples, customization and output length exercised.
- Independent PyCryptodome 4.7.0 cross-check agrees for all recorded vectors and tested boundaries.
- The bool-as-int API edge case was fixed and regression-tested.

**Still open:**

- Full independent review of all 24 Keccak round constants and Theta/Rho/Pi/Chi/Iota indexing.
- Complete absorption, squeezing, suffix, padding and XOF review.
- Historical 16th-round constant correction review.
- Review requested in [Issue #4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4) remains open/unassigned.
- Canonical GI/model serialization is a separate schema problem; TupleHash does not define it.
- Python reference code is not constant-time or production-ready.

Primary files:
- `04_IMPLEMENTATIONS/Python/keccak_ref.py`
- `05_VALIDATION/test_keccak_ref.py`
- `05_VALIDATION/tuplehash_independent_crosscheck.py`
- `08_AGENTS/REVIEWS/CRYPTO_INDEPENDENT_CROSSCHECK_2026-12-05.md`
- `02_CRYPTOGRAPHY/TupleHash/TUPLEHASH_R1_RESEARCH_NOTE.md`

**Security comparison retained:** a 1024-bit TupleHash256 output has a 256-bit generic security-strength ceiling; it is not 512-bit security. For a 256-bit output, SHA-256d retains approximately the 128-bit generic birthday collision bound. Output width and security strength must remain distinct.

### 3.3 GI mathematical work

**Completed / derived / tested:**

- Exact I-branch recurrence reduction:
  `I_(t+1) = q I_t + epsilon2 g_t`, where `q = 1 + epsilon2 beta`.
- Exact finite-sum solution and homogeneous multiplier classification.
- Boundary cases `q = -1.1, -1, -0.5, 0, 0.5, 1, 1.1` tested.
- Constant-forcing fixed point and `beta = 0) linear-drift case recorded.
- Candidate 4×4 coupled closure written as an explicit state matrix.
- Conditional spectral-radius result `rho(A) > 1` derived under positive/non-negative closure assumptions.
- `O=0`, negative `O`, non-positive H9 and negative-beta cases documented as outside the positive-matrix proof or requiring a new derivation.

**Still open:**

- The candidate 4×4 closure is not the original GI specification.
- The complete `gamma(t)` law is not available in the handover extract.
- H9 has a semantic description but no operational formula, scale, unit, domain, dependency or time law.
- M4 is an analogy, not a calibrated mathematical variable.
- Complete time indexing, units, parameter domains, admissible state space and the Luck integral state remain unresolved.
- Full original-system stability and empirical predictive validity are not established.
- Independent mathematical review requested in [Issue #5](https://github.com/NagyLP/ARAKR-RESEARCH/issues/5) remains open/unassigned.

Primary files:
- `01_GI_MATHEMATICS/GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`
- `01_GI_MATHEMATICS/GI_STATE_SPACE_DIMENSION_AUDIT_R1.md`
- `08_AGENTS/REVIEWS/GI_I_BRANCH_STABILITY_BOUNDARIES_2026-12-05.md`
- `08_AGENTS/REVIEWS/GI_COUPLED_CLOSURE_PROOF_REVIEW_2026-12-05.md`
- `04_IMPLEMENTATIONS/Python/gi_recurrence_probe.py`

### 3.4 CPU timing-jitter and clock research

**Completed / implemented:**

- Corrected the distinction between Jitterentropy-style execution-time jitter and direct physical oscillator/PLL phase-noise measurement.
- Documented Jitterentropy's NIST Non-Physical source classification and platform-specific certificates; the validated entropy values are not transferred to ARAKR or other hardware.
- Documented the distinction between TSC ticks, actual core-frequency telemetry, and oscillator phase noise.
- Added an x86/x64 C++ RDTSCP timing probe around a deterministic memory-access workload.
- Added CSV schema/arithmetic validator, metadata sidecar and descriptive JSON analysis tool (on the current development branch).
- Added metadata cross-checks: declared sample count, iterations per sample and working-set size must match the CSV; malformed sidecars are rejected.
- Added Linux/GCC compile + smoke workflow and Windows/MSVC compile + CLI workflow.
- On the tool's AMD EPYC 9V74 environment, a local five-sample smoke run compiled, executed and passed CSV structure validation.
- GitHub Actions compiled the probe with GCC and MSVC and completed structural smoke checks. PR #54/#56 added the descriptive analyzer and strict metadata/CSV consistency checks; PR #56's Python, Linux/GCC and Windows/MSVC checks passed. These checks validate instrumentation and records, not entropy quality.

**Still open:**

- No measurement has been collected from the Kapitány's own PC.
- The current probe records TSC deltas; it does not read live core frequency, APERF/MPERF, or direct PLL phase noise.
- APERF/MPERF and Linux `intel_pstate` tracepoints are documented as optional, separate telemetry paths, not integrated in the probe.
- No ARAKR raw-source min-entropy estimate exists.
- No SP 800-90B source assessment, source health tests, conditioner, DRBG or cryptographic key output has been implemented.
- Direct oscillator/PLL phase-noise measurement remains a separate hardware-instrumentation hypothesis.

Primary files:
- `02_CRYPTOGRAPHY/CPU_CLOCK_JITTER_ENTROPY_RESEARCH_R1.md`
- `04_IMPLEMENTATIONS/Cpp/cpu_timing_probe.cpp`
- `04_IMPLEMENTATIONS/Cpp/CPU_TIMING_PROBE_README.md`
- `05_VALIDATION/validate_cpu_timing_probe.py`
- `05_VALIDATION/analyze_cpu_timing_probe.py`
- `05_VALIDATION/test_analyze_cpu_timing_probe.py`
- `.github/workflows/cpu-timing-probe-smoke.yml`

### 3.5 AI parameters and model integrity

**Completed / documented:**

- MASTER-R1 Section 7 source-to-repository traceability audit.
- Candidate pipeline: model artifacts → format-aware parser → canonical manifest → canonical tensor byte stream → TupleHash256/SHAKE256 fingerprint → authenticated provenance.
- Exact-format issues documented: tensor order, names, shapes, dtype, endian, quantization metadata, NaN payloads, signed zero, sparse representation, tokenizer/configuration/adapters/assets and manifest versioning.
- Explicit rule: model weights and their hashes are not cryptographic keys or entropy merely because the model has many numerical parameters.
- AI-as-hypothesis-generator and AI–GI–CRYPTO responsibilities documented as research directions.

**Still open:**

- No canonical checkpoint format is frozen.
- No real checkpoint parser or serializer is implemented.
- No actual model-weight fingerprint has been generated.
- No signed model manifest or verified provenance workflow exists.
- No independent parser or second implementation has reproduced a model fingerprint.

Primary files:
- `03_AI_PARAMETERS/README.md`
- `03_AI_PARAMETERS/MASTER_R1_SECTION_7_TRACEABILITY.md`

### 3.6 AI-generated public cryptographic parameters

This is a different direction from hashing AI model weights.

**Completed:** the research note records that AI may search for candidate public parameter sets (for example S-boxes, permutations or round constants), and defines the need for deterministic generation, structural properties and independent cryptanalysis.

**Not completed:** no accepted parameter set, generator, full cipher specification, cryptanalytic assessment or independent security review exists.

### 3.7 WidePipe / UltraPipe

- GI-WIDEPIPE-1024: theoretical target only (2048-bit internal state / 1024-bit output).
- GI-ULTRAPIPE: longer-term target only (4096-bit internal state / 2048-bit output).
- Neither has a complete public construction, security proof, tested implementation or independent review.
- A wider internal state or output does not, by itself, prove a stronger security level.

---

## 4. Active branch and pull request status

### PR #53 — merged

[PR #53](https://github.com/NagyLP/ARAKR-RESEARCH/pull/53) merged into `master` on 2026-12-05 at `7abafab2525dec9873071928687a59370c2f0a86`.

Scope:
- CPU timing probe implementation and Linux/Windows build workflows.
- Jitterentropy classification correction and current NIST reference set.
- APERF/MPERF and `intel_pstate` telemetry guidance.
- Separation of execution-time jitter, physical oscillator/PLL noise and DVFS telemetry.
- AI-generated public crypto parameters as a distinct workstream.

Post-merge checks on the master commit:
- Python research suite [#47579690397](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47579690397): SUCCESS.
- CPU timing probe [#47579690386](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47579690386): Linux/GCC smoke and Windows/MSVC compile/CLI checks SUCCESS.

### PR #54 — CPU timing analysis R1

[PR #54](https://github.com/NagyLP/ARAKR-RESEARCH/pull/54) merged on 2026-12-07 at `b0a6b6c1feaa80115b51187006e0e866410c1466`.

- Added the descriptive CPU timing JSON analyzer and its initial seven unit tests.
- Extended the Linux/GCC smoke workflow to run the analyzer and upload its JSON output.
- PR Python, CPU smoke, SHA-02, full-header and TupleHash checks all passed.

### PR #56 — CPU timing metadata integrity hardening

[PR #56](https://github.com/NagyLP/ARAKR-RESEARCH/pull/56) merged on 2026-12-07 at `bf0bec043ee8b096ae785f27b6f88520150b7138`.

- The analyzer now validates required sidecar fields, rejects malformed metadata lines, and checks that declared sample count, iterations and working-set size match the CSV.
- It checks RDTSCP capability and records `metadata_consistency: PASS` only after successful cross-validation.
- Regression coverage increased from 7 to **12 targeted tests**.
- PR checks: Python #47721859201, CPU timing smoke #47721859131 (Linux/GCC and Windows/MSVC), SHA-02 #47721859178, full-header integration #47721859093 and TupleHash #47721859142 — all SUCCESS.

### PR #57 — documentation synchronization merged

[PR #57](https://github.com/NagyLP/ARAKR-RESEARCH/pull/57) merged on 2026-12-07 at `d3afbd712d79558a8db9eeae476dd4952907ee6b`.

It synchronized the root README, project-state record, command log and phase-lock record to the post-PR #56 master baseline. Its required CI checks all passed:
- Python research suite [#47722153429](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47722153429) — SUCCESS.
- CPU timing smoke [#47722153442](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47722153442) — SUCCESS.
- SHA-02 [#47722153472](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47722153472) — SUCCESS.
- Full CBlockHeader integration [#47722153540](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47722153540) — SUCCESS.
- TupleHash cross-check [#47722153512](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47722153512) — SUCCESS.

### PR #55 — superseded

PR #55 was closed without merging after PR #57 established the new master baseline. Its remaining documentation changes are being carried forward from the current master; no stale branch history is being force-pushed.

### PR #58 — documentation synchronization merged

[PR #58](https://github.com/NagyLP/ARAKR-RESEARCH/pull/58) merged on 2026-12-07 at `b404cd59812246f8159900668a76063a59162151`. It refreshed the CPU-jitter research note, cryptography/implementation/validation indexes and repository status after PR #57. It was documentation-only; the CPU analyzer and its 12 targeted tests were already on master from PR #54/#56.

### Recently merged PRs

- **#50** — MASTER-R1 Section 7 traceability and SHA-256d / TupleHash256 security comparison.
- **#51** — CPU timing-jitter and AI parameter research note.
- **#52** — Jitterentropy source classification correction and oscillator/PLL research distinction.
- **#53** — CPU timing probe implementation, NIST source classification correction and AI-generated public parameter research.
- **#54** — Descriptive CPU timing sample analysis and initial tests.
- **#45** — native Bitcoin Core v27.0 Proof-of-Work runtime integration.
- **#56** — CPU timing metadata-integrity checks and expanded regression tests.
- **#57** — post-PR #56 repository documentation synchronization.
- **#58** — post-PR #57 documentation synchronization.
- **#59** — restore long-horizon research roadmap and synchronize proposal indexes.
- **#60** — initial SHA-02 Core C1 midstate test scaffold; its first overlay/fixture was corrected by PR #61.
- **#61** — direct pinned Core C1 midstate PASS, corrected SHA-02 audit and 82% status update.
- **#62** — post-SHA-02 documentation synchronization.
- **#63** — extended field-theory specification and scalar-tensor probe (proposed research; not a validated physical theory).
- **#64** — ISR01 fixed-round inverse proof, tests, claim register and trace schema; merged by repository owner.
- **#66** — pinned Python CI dependencies and explicit pytest discovery for scalar-tensor tests; merged, with the model failure left visible.
- **#68** — post-merge status synchronization and NIST FIPS 180-4 publication-status note; merged by rebase.

## 5. Independent review queue

These three review issues remain **OPEN / UNASSIGNED**:

| Issue | Review target | Status |
|---|---|---|
| [#4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4) | Keccak-f[1600], SHAKE256, TupleHash256 full implementation audit | OPEN / UNASSIGNED |
| [#5](https://github.com/NagyLP/ARAKR-RESEARCH/issues/5) | Original GI recurrence, dimensions and conditional stability | OPEN / UNASSIGNED |
| [#7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7) | Bitcoin Core v27.0 SHA-02 source and PoW path | OPEN / UNASSIGNED |

The existence of a reviewer profile or issue template is not evidence that an agent session is running or that an independent review has occurred.

---

## 6. Governance and phase locks

The following controls remain reserved to the Kapitány:

- Opening or closing a research phase.
- Authorizing SHA-03.
- Authorizing ARAKR training.
- Authorizing new agents.
- Accepting a final architecture.

**SHA-03: LOCKED.**  
**ARAKR training: LOCKED.**  
**Final architecture acceptance: NOT GRANTED.**

No document, branch, CI result or test may imply that a lock has been lifted without an explicit decision by the Kapitány.

---

## 7. Evidence labels

Every substantive claim must be classified as one of:

- SOURCE_FACT — supported directly by an identified source or source code.
- DERIVATION — mathematical result with reproducible steps.
- EXECUTED_TEST — actually run, with environment and output recorded.
- INDEPENDENTLY_VERIFIED — checked by a separate implementation or independent reviewer.
- HYPOTHESIS — proposed but not established.
- PROPOSED_ARCHITECTURE — design proposal, not validated.
- OPEN_QUESTION — not yet investigated or unresolved.

Never report a test, commit, upload, measurement or independent verification as completed unless its evidence is archived.

## 8. Experiment record requirements

Each experiment must record:

1. Experiment ID and timestamp.
2. Source-code version / commit.
3. Runtime environment, compiler, hardware and relevant ISA.
4. Parameters and exact input.
5. Expected result and actual result.
6. Deviations and anomalies.
7. Evidence classification and status.
8. Independent verification status.
9. Archive location and reproducibility instructions.

## 9. Cryptographic design baseline

- SHA-256d output: 256 bits; generic birthday collision work is approximately 2^128.
- SHAKE256 with a 1024-bit requested output: 128 bytes; generic security strength remains capped at the 256-bit level.
- TupleHash256 with fixed `L=1024`: 128 bytes; generic collision/preimage strength is still bounded by the 256-bit TupleHash256 security-strength ceiling.
- TupleHash protects tuple element boundaries but does not choose the canonical ARAKR state schema.
- A digest alone does not authenticate the publisher; signed provenance is a separate requirement.
- A custom construction must not be called secure without a complete specification, threat model, cryptanalytic analysis, implementation review and independent expert review.

## 10. Working principles

Prefer falsifiable claims, reproducible experiments, explicit uncertainty and independent validation. Preserve original definitions and reference values. Record revisions as new versions rather than silently overwriting the baseline.

**This README is a live research-status snapshot, not a claim that the ARAKR architecture is complete or production-ready.**


## ISR01 branch update — 2026-12-07

PR #64 (ISR01 implementation) and PR #66 (CI dependency/test-discovery correction) are merged. PR #66 was reported by GitHub as merged by repository owner NagyLP at `2026-12-07T22:07:06Z`, merge commit `2e64901f185bb6ea024f10278e1ed5dd15c5d7cb`; the assistant did not call a merge action. The prior push run [#47929012416](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929012416) passed 74 unittest-discovered tests and generated the 192-record ISR01 bundle (artifact #16107323420). Crucially, explicit pytest collection exposed a scalar-tensor numerical failure: 6 passed, 1 failed (`test_evolve_field_no_nan_or_inf`). The same failure is present on master in [run #47930512450](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512450); see [Issue #67](https://github.com/NagyLP/ARAKR-RESEARCH/issues/67) for the action-variation, normalization, metric-equation, Λ and conservation gaps. The scalar-tensor model was not patched or silently weakened. Independent SHA-256 proof review remains pending; CL-007 remains OPEN_NOT_PROVEN.


## Post-PR #68 master verification — 2026-12-07

Current master HEAD is 0d6c9a84d3db949f07f7934fcaea9779b6711f3a (PR #68 rebase merge). The newest master Python run [#47931825055](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47931825055) remains FAILED: the 74 unittest-discovered tests pass, but the explicit pytest scalar-tensor suite reports 6 passed / 1 failed because test_evolve_field_no_nan_or_inf reaches Inf. The follow-on ISR01 trace-generation/upload steps were skipped. The newest master CPU smoke [#47931824865](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47931824865) passes on Linux/GCC and Windows/MSVC.

Issue #67 remains OPEN. No scalar-tensor equations, implementation or assertions were changed to suppress the failure. The previously uploaded 192-record ISR01 artifact #16107323420 remains valid evidence from its earlier successful run #47929012416; it was not regenerated by the failed latest master workflow. The SHA-256 inverse proof still needs independent review, and CL-007 remains OPEN_NOT_PROVEN.
