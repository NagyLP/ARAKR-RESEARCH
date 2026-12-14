# CL-007 r=3 Fixed-Target Reduced-Residual Alternate-Preimage Search — Preregistration R1

**Experiment ID:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214
**Experiment class:** CONFIRMATORY
**Research cycle stage:** Modell → Teszt; fixed-target reduced-residual search
**Date/time (UTC or explicit timezone):** 2026-12-14 (Europe/Budapest)
**Responsible researcher:** Elsőtiszt, under explicit Kapitány authorization
**Authorization and phase-lock check:** Kapitány authorized the CL-007 follow-up research on 2026-12-14. SHA-03 remains LOCKED; ARAKR training remains LOCKED; no agent creation/activation or final architecture acceptance is authorized by this experiment.

## Identity and classification

**Research line and claim ID(s):** CL-007; CL-031; fixed-schedule r=3 compression alternate-preimage query.
**Claim class:** EXECUTED_TEST / INCONCLUSIVE_SOLVER_QUERY unless a verified SAT witness or sound UNSAT result is produced.
**Experiment class:** CONFIRMATORY
**Research cycle stage:** Adat → Mintázat → Modell → Teszt.
**Research question / falsifiable claim:** For one frozen padded-abc message schedule and one frozen 8-word target C0 generated from the fixed initial state H0 below, does there exist a second three-round free-start chaining state H1 != H0 satisfying C3(H1)=C0?
**Hypothesis and version:** H-CL007-R3-ALT-PREIMAGE-FIXED-TARGET-R1. No prior expectation of SAT or UNSAT is assumed.
**Parent model ID:** ARAKR-CL007-ELIMINATION-R1 / ARAKR-CL007-BITVECTOR-R1
**Model/specification ID and version:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-R1
**Equations, variables, units and conventions:** All eight state words and message words are 32-bit elements of Z/(2^32 Z). The schedule is abc_schedule() from the canonical repository reference. The three-round compression is C3(H)=H+P3(H) word-wise modulo 2^32. The target is C0=C3(H0). The fixed initial state is H0=(0x243f6a88,0x85a308d3,0x13198a2e,0x03707344,0xa4093822,0x299f31d0,0x082efa98,0xec4e6c89). The known free tuple is x0=(H0[4],H0[5],H0[6]). The existing r=3 elimination reconstruction H_C(e,f,g) satisfies output coordinates 3..7 identically. Define G_(3,C)(e,f,g) as the first three words of C3(H_C(e,f,g))-C. The exact query is exists (e,f,g) in (Z/(2^32 Z))^3 such that G_(3,C0)(e,f,g)=0 and (e,f,g) != x0. The search domain therefore has 96 symbolic bits; no T3 collision-difference constraint is used or needed for a fixed-target preimage query.
**Assumptions, domain and exclusions:** One target C0 only; one fixed complete padded-abc schedule; exactly three SHA-256 working rounds and feed-forward; arbitrary 96-bit free tuple; exact existing r=3 elimination map. Excludes other targets, other schedules, four or more rounds, full 64-round compression, arbitrary digest preimages, SHA-256d, Bitcoin attacks and ECDLP.
**Development/refinement data IDs and SHA-256:** NOT_APPLICABLE — no fitted or sampled model; fixed symbolic problem.
**Validation data IDs and SHA-256:** Fixed target C0 is deterministically computed from H0 and abc_schedule(); formula and target are archived in the solver manifest.
**Post-refinement holdout/external data IDs and SHA-256:** NOT_APPLICABLE — this is an exact fixed-domain symbolic question, not statistical fitting.
**Data overlap/leakage statement:** NOT_APPLICABLE — no empirical sample selection; exact target and full 96-bit residual domain are preregistered.
**NOT_APPLICABLE rationale for data split, if relevant:** A holdout split is not meaningful for a fixed-target symbolic decision problem. Substitute checks are a separately written inverse-round implementation, an exact 32-bit BitVec forward model, deterministic reconstruction tests, exact formula archival and a reproducible solver environment.
**Original evidence IDs that must remain linked:** CL007_MULTIRC_STRUCTURAL_THEOREMS_R1.md; CL007_MULTIRC_ELIMINATION_CASCADE_R1.md; CL007_DIFFERENTIAL_BIDIRECTIONAL_R1.md; CL007_FIXED_POINT_VECTORS_R1.json; r=1/r=2 collision witness reports.

## Data provenance and separation

**Data source and provenance:** Canonical SHA-256 K constants and padded-abc message schedule from the existing repository reference implementation. The fixed H0 value is specified above; no random generation is used.
**Development/refinement data IDs and SHA-256:** NOT_APPLICABLE — no fitting.
**Validation data IDs and SHA-256:** Fixed known preimage H0, its target C0, and deterministic formula archive; hashes are recorded by the execution runner.
**Post-refinement holdout/external data IDs and SHA-256:** NOT_APPLICABLE — finite symbolic domain is tested as a whole by the solver, conditional on its exact encoding.
**Data overlap/leakage statement:** NOT_APPLICABLE — no learned dataset or train/test split.
**NOT_APPLICABLE rationale for data split, if relevant:** The query is a fixed symbolic decision problem. The independent oracles are direct Python compression using the existing reference, a separate forward-round implementation, and Z3 32-bit BitVec evaluation.

## Initial and post-refinement test plan

**Initial tests, including differential/reference tests where applicable:** (1) For deterministic arbitrary target/free tuples, the new symbolic reconstruction must equal existing Python reconstruct() word-for-word. (2) The symbolic 3-coordinate residual must equal existing Python residual(). (3) The last five output coordinates must be zero for every tested arbitrary target/free tuple. (4) For the fixed H0, reconstruct(C0,x0)=H0 and residual(C0,x0)=0. (5) Inspect the generated solver formula: exactly three 32-bit symbolic variables and explicit exclusion of x0; no hidden T3 restriction.
**Post-refinement tests on fresh/holdout data or justified substitute:** No refinement is planned in R1. Any changed reconstruction equation, target or encoding creates R2 and requires new preregistration. The same deterministic identity tests remain regression controls; a confirmatory claim about another target requires a separately frozen target.
**Regression, boundary and invalid-input tests:** Word normalization modulo 2^32; exact three-word free tuple length; schedule length at least 3; invalid timeout rejected; SAT witness must be distinct and match all eight output words under three independent forward paths; formula and manifest hashes agree.
**Metrics, tolerances, measurement resolution and statistical power (if empirical):** Solver status; exact configured timeout 60,000 ms; elapsed wall-clock milliseconds; Z3 version; 96 symbolic bits; formula byte count and SHA-256; fixed target and free tuple. No statistical sampling.
**Independent implementation/oracle and comparison method:** For SAT, recompute both H0 and alternate H1 with the Python reference compression, the separate sha256_round_inverse.forward_round implementation, and the Z3 BitVec forward model. The exact residual builder is tested against the existing Python elimination reference.
**Acceptance criteria:** SAT is reported only when H1 != H0, all 8 words of C3(H1) equal C0 under all independent forward checks, and the exact SMT-LIB/JSON/manifest are archived. UNSAT is reported only as NO_ALTERNATE_PREIMAGE_FOR_THIS_TARGET for this one C0, one schedule and three rounds, conditional on model/solver correctness. UNKNOWN remains inconclusive.
**Rejection criteria:** Any reconstruction/residual mismatch, failed forward check, formula-scope mismatch, missing target state, or corrupted archive is a technical failure, not a scientific negative.
**Stop conditions and technical-failure classification:** Stop at Z3's configured 60,000 ms timeout. Do not silently repeat with a longer timeout or substitute a new target. Any new target, encoding, solver strategy or timeout requires a separately identified preregistration.
**Rules for UNKNOWN, timeout, missing data and failed reproduction:** UNKNOWN/timeout is INCONCLUSIVE, neither UNSAT nor evidence for injectivity/non-injectivity. Preserve reason_unknown and exact formula. Missing dependencies or failed forward checks are TECHNICAL_FAILURE.
**What result would falsify the stated injectivity-for-this-target claim:** A verified distinct alternate state H1 with C3(H1)=C0 disproves uniqueness of the preimage for this target. UNSAT establishes only target-specific uniqueness.

## Acceptance, rejection and stop conditions

**Acceptance criteria:** SAT is reported only when H1 differs from H0, all eight C3 output words equal C0 under the Python reference, the independent round implementation and the Z3 BitVec forward model, and the exact SMT-LIB/JSON/manifest are archived. UNSAT is reported only as NO_ALTERNATE_PREIMAGE_FOR_THIS_TARGET for this one C0, schedule and r=3, conditional on model/solver correctness. UNKNOWN remains inconclusive.
**Rejection criteria:** Any reconstruction/residual mismatch, failed forward check, formula-scope mismatch, missing target state, or corrupted archive is a technical failure, not a scientific negative.
**Stop conditions and technical-failure classification:** Stop at Z3's configured 60,000 ms timeout. Do not silently repeat with a longer timeout or substitute a new target. Any new target, encoding, solver strategy or timeout requires a separately identified preregistration.
**Rules for UNKNOWN, timeout, missing data and failed reproduction:** UNKNOWN/timeout is INCONCLUSIVE, neither UNSAT nor evidence for injectivity/non-injectivity. Preserve reason_unknown and exact formula. Missing dependencies or failed forward checks are TECHNICAL_FAILURE.
**What result would falsify the stated injectivity-for-this-target claim:** A verified distinct alternate state H1 with C3(H1)=C0 disproves uniqueness of the preimage for this target. UNSAT establishes only target-specific uniqueness.

## Reproducibility and environment

**Exact command/procedure:** PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_r3_residual_demo.py --timeout-ms 60000 --output-dir build/cl007-r3-fixed-target-residual --source-revision $GITHUB_SHA
**Random seed(s) or deterministic-input declaration:** Deterministic H0 and deterministic padded-abc schedule; no random seed.
**Runtime environment and hardware:** GitHub-hosted Ubuntu runner; exact platform and Python version recorded in manifest.
**Compiler/interpreter and exact version:** CPython 3.13.x.
**Dependencies and exact versions:** z3-solver==5.5.0.0; Python standard library for all other modules.
**Expected outputs and oracle:** One JSON result; exact SMT-LIB formula; manifest with target, H0, known tuple, schedule prefix, solver, timeout, source revision and hashes. SAT witness must pass three independent forward paths.
**Output/log/artifact paths:** build/cl007-r3-fixed-target-residual/; GitHub Actions artifact ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-R1.
**Artifact SHA-256 after execution or NOT_RECORDED before execution:** NOT_RECORDED before execution; fill from the actual uploaded artifact after the one preregistered run.
**Owner and authorization / phase-lock check:** Elsőtiszt under Kapitány authorization 2026-12-14; no phase lock is changed.
**Evidence graph node IDs:** CLAIM-CL007-R3-FIXED-TARGET,DATA-CL007-R3-TARGET,MODEL-CL007-R3-RESIDUAL,IMPL-CL007-R3-RESIDUAL,TEST-CL007-R3-RESIDUAL,RUN-CL007-R3-RESIDUAL,ART-CL007-R3-RESIDUAL.

## Evidence graph and archive plan

**Planned edges:** Claim INPUTS_FIXED Data; Claim MODELED_BY Model; Model IMPLEMENTED_BY Implementation; Test TESTS_MODEL Model; Test VALIDATES_CLAIM Claim; Test EXECUTED_IN Run; Run PRODUCED Artifact.
**Claim register destination:** CL-031 remains OPEN until a verified witness or scoped UNSAT is reviewed. No general r>=3 claim status is changed by this experiment.
**Negative-results disposition and archive destination:** UNKNOWN is added to 10_RESEARCH_NEGATIVES/NEGATIVE_RESULTS_REGISTER.csv as INCONCLUSIVE_SOLVER_QUERY only after the actual run; a technical failure is NOT_A_RESULT/TECHNICAL_FAILURE as appropriate.
**Model/version lineage destination:** CL007_MULTIRC_ELIMINATION_R1 parent; new fixed-target residual model R1.
**Independent reviewer / independence requirement:** Python reference + separate round implementation + Z3 BitVec; independent external proof review remains required for promotion beyond this bounded experiment.
