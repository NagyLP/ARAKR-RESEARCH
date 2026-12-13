# CL-007 64-Round Global Two-State Query — 5-Minute Timeout Test Preregistration R1

**Experiment ID:** ARAKR-CL007-64R-GLOBAL-5MIN-20261213  
**Experiment class:** CONFIRMATORY  
**Research cycle stage:** Újabb Teszt — repeat of the frozen complete two-state query with a longer solver timeout  
**Date/time (UTC or explicit timezone):** 2026-12-13 (Europe/Budapest)  
**Responsible researcher:** Elsőtiszt, under explicit Kapitány request  
**Authorization and phase-lock check:** Kapitány explicitly requested this bounded 5-minute solver test. This does not open SHA-03, authorize ARAKR training, activate agents or accept a final architecture.  
**Research line and claim ID(s):** CL-007; fixed-schedule 64-round free-start compression injectivity  
**Status before execution:** PREREGISTERED / NOT_YET_EXECUTED

## Identity and classification

## Research question and model lineage

**Research question / falsifiable claim:** Does the exact global two-state QF_BV query for the complete 64-round free-start compression map under the single fixed padded-abc schedule return SAT, UNSAT or UNKNOWN when the Z3 solver timeout is 300,000 ms instead of 60,000 ms?  
**Hypothesis and version:** H-CL007-64R-FIXED-ABC / R1. The mathematical status is unknown; increasing the timeout is a resource-bound variation, not a prior expectation that SAT or UNSAT will occur.  
**Parent model ID:** ARAKR-CL007-64R-GLOBAL-INJECTIVITY-MODEL-R1  
**Model/specification ID and version:** ARAKR-CL007-GLOBAL-64R-PAIR-MODEL-R1  
**Equations, variables, units and conventions:** Let P64(H;W,K) be the 64-round SHA-256 working-state transform for the fixed 64-word padded-abc schedule W and canonical SHA-256 constants K. Define C64(H)=H+P64(H;W,K) word-wise modulo 2^32. Encode H2=H1+Delta modulo 2^32, with 8 arbitrary 32-bit words in H1 and 8 arbitrary 32-bit words in nonzero Delta. Query: P64(H1+Delta;W,K)-P64(H1;W,K)=-Delta modulo 2^32. There are 512 unconstrained symbolic input bits. No T1/T2/T3 restriction or other difference restriction is added. Timeout unit: milliseconds; solver timeout exactly 300000 ms.  
**Assumptions, domain and exclusions:** Exact current repository QF_BV model; one complete padded-abc schedule only; all distinct 256-bit chaining-state pairs are covered for that fixed schedule. This is not a query over every possible message schedule. It does not test SHA-256d, message/digest collisions, preimages, Bitcoin address collisions or ECDLP.  
**Pattern currently inferred from the data:** The unchanged complete-domain formula has repeatedly returned UNKNOWN/timeout at a 60,000 ms configured limit; no SAT witness and no UNSAT proof were produced.  
**Alternative interpretations to be tested:** A longer budget may permit SAT, UNSAT or still UNKNOWN. The result is not assumed in advance.  
**Original evidence IDs that must remain linked:** RUN-49150532072; ART-16691751910; CLAIM-CL007-64R-FIXED-ABC; MODEL-CL007-64R-GLOBAL; IMPL-CL007-GLOBAL64; TEST-CL007-64R-60S-BASELINE.  
**Expected model change, if this is a refinement:** None. The compression model, schedule, constants, bit-vector encoding, assertions and solver version remain frozen. Only the configured Z3 timeout changes from 60,000 to 300,000 ms.

## Data provenance and separation

**Data source and provenance:** Deterministic canonical abc_schedule() and repository SHA-256 K constants from source commit d803b318eacd10134ba70c096198509c62f7df1e.  
**Development/refinement data IDs and SHA-256:** NOT_APPLICABLE — no training or fitted model; fixed symbolic model.  
**Validation data IDs and SHA-256:** NOT_APPLICABLE — no empirical sample set; validation is formula identity and forward-model semantics.  
**Post-refinement holdout/external data IDs and SHA-256:** NOT_APPLICABLE — no empirical data or model refinement; full symbolic pair-domain query remains unchanged.  
**Data overlap/leakage statement:** NOT_APPLICABLE — symbolic exhaustive-domain encoding; no sampled empirical dataset.  
**Duplicate/near-duplicate/derived-data leakage check:** NOT_APPLICABLE — no empirical dataset.  
**NOT_APPLICABLE rationale for data split, if relevant:** This experiment searches the same complete 512-bit symbolic two-state domain as the 60-second baseline; there is no train/validation/holdout split. Controls are exact source/formula comparison, the existing independent forward implementation used for any SAT witness, and preservation of the prior run as a separate record.

## Initial and post-refinement test plan

**Initial tests, including differential/reference tests where applicable:** Verify unchanged source implementation, unchanged 64-word schedule and constants, 512-bit unrestricted two-state encoding, nonzero Delta, absence of T3 constraints, and equality of the resulting SMT-LIB formula digest with baseline c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa. The longer timeout must not alter any assertion.  
**Post-refinement tests on fresh/holdout data or justified substitute:** No model refinement occurs. This is a separate solver-budget repeat of the same frozen formula; empirical holdout data are inapplicable. If SAT, require Python recompression, independent sha256_round_inverse.forward_round recompression and Z3 BitVec forward verification, as already enforced by the runner. If UNSAT, preserve the complete formula and all solver metadata; independent mathematical review remains a separate gate.  
**Regression, boundary and invalid-input tests:** Existing global-injectivity builder tests; positive timeout validation; 64-round query path; exact formula hash comparison; complete_domain_query=True; existing SHA-256 compression regression suite.  
**Independent implementation/oracle and comparison method:** For SAT only, the runner compares both endpoints in cl007_multirc_probe.compress_r, the separate sha256_round_inverse.forward_round implementation and the BitVec verifier. These are forward witness checks, not an independent proof of UNSAT.  
**Metrics, tolerances, measurement resolution and statistical power (if empirical):** Solver status; configured timeout 300,000 ms; elapsed wall-clock milliseconds around the complete solve wrapper; solver version; complete-domain flag; formula SHA-256; artifact ZIP SHA-256. No statistical sampling.  
**Exact tested domain and excluded cases:** All distinct 256-bit chaining-state pairs for one fixed, full padded-abc 64-round schedule; no T3 restriction. Excludes other schedules, multi-block message search, SHA-256d, digest/preimage claims and security-impact claims.

## Acceptance, rejection and stop conditions

**Acceptance criteria:** Record exactly one of: COLLISION_FOUND only with all required independent forward checks passing; INJECTIVE_FOR_FIXED_SCHEDULE only on complete-domain UNSAT; or UNKNOWN with exact solver reason. Formula digest must match the 60-second baseline if the encoding is unchanged.  
**Rejection criteria:** Any formula-hash mismatch, schedule/model drift, failure to set 300,000 ms, missing run output or a SAT witness failing any independent forward check invalidates the run as a technical failure, not a mathematical result.  
**Stop conditions and technical-failure classification:** Stop at Z3's configured 300,000 ms timeout. Do not retry with a still longer timeout within this experiment. Missing dependencies, corrupted artifact, failed recompression or altered formula are TECHNICAL_FAILURE.  
**Rules for UNKNOWN, timeout, missing data and failed reproduction:** UNKNOWN/timeout is INCONCLUSIVE, not UNSAT and not evidence for injectivity or non-injectivity. Preserve exact reason_unknown; never promote a timeout.  
**What result would falsify the stated claim:** A verified SAT witness falsifies injectivity for this one fixed schedule. A sound complete-domain UNSAT result establishes injectivity only for this one fixed schedule, conditional on model/solver correctness.  
**What the result will not establish:** Universal injectivity/non-injectivity across all schedules, a full SHA-256 message/digest collision, SHA-256d collision, preimage, Bitcoin/ECDLP result or practical cryptographic attack.

## Reproducibility and environment

**Exact command/procedure:** PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_64r_injectivity_demo.py --timeout-ms 300000 --output-dir build/cl007-64r-injectivity --source-revision $GITHUB_SHA.  
**Random seed(s) or deterministic-input declaration:** Deterministic; no random seed.  
**Runtime environment and hardware:** GitHub-hosted Ubuntu runner; CPython 3.13; record runner platform/CPU fields from the actual workflow environment where exposed; do not infer processor model.  
**Compiler/interpreter and exact version:** CPython 3.13.x; exact patch version recorded in manifest.  
**Dependencies and exact versions:** z3-solver==5.5.0.0; workflow also installs numpy==2.3.3 and pytest==8.4.2 for the standard suite; exact Z3 engine version recorded by the runner.  
**Source commit:** d803b318eacd10134ba70c096198509c62f7df1e (documentation/governance snapshot; query implementation unchanged).  
**Intended implementation commit or NOT_YET_CREATED:** Existing query source: 04_IMPLEMENTATIONS/Python/cl007_global_injectivity.py at blob 17dae97e683ffc247adc40e315069714cd08dfcc; runner cl007_64r_injectivity_demo.py at blob da47280ab439df77718f7799bd76ed552e0dcecb. No query/model source change is planned.  
**Expected outputs and oracle:** JSON result and manifest with status, elapsed time, timeout_ms=300000, solver version, exact schedule, formula digest and complete_domain_query=true; exact SMT-LIB formula. Any witness must be checked through the three forward paths.  
**Complete log destination:** GitHub Actions Python research test suite log for this experiment branch.  
**Artifact destination and SHA-256 plan:** build/cl007-64r-injectivity/; upload exact SMT-LIB, JSON and manifest; record GitHub artifact ID, size and SHA-256 digest; independently download and rehash if supported.  
**Artifact SHA-256 after execution or NOT_RECORDED before execution:** NOT_RECORDED — fill from actual workflow artifact after execution.  
**Owner and authorization / phase-lock check:** Kapitány requested this bounded test; no locked phase is opened.

## Evidence graph and archive plan

**Evidence graph node IDs:** CLAIM-CL007-64R-FIXED-ABC,DATA-CL007-ABC-64R,MODEL-CL007-64R-GLOBAL,IMPL-CL007-GLOBAL64,TEST-CL007-64R-60S-BASELINE,TEST-CL007-64R-5MIN,RUN-CL007-64R-5MIN,ART-CL007-64R-5MIN.  
**Planned edges (DERIVED_FROM / IMPLEMENTED_BY / TESTED_BY / EXECUTED_IN / PRODUCED / REVIEWED_BY / other):** CLAIM INPUTS_FIXED DATA; CLAIM MODELED_BY MODEL; MODEL IMPLEMENTED_BY IMPL; TEST REPEATS TEST-CL007-64R-60S-BASELINE; TEST USES MODEL; TEST EXECUTED_IN RUN; RUN PRODUCED ART.  
**Claim register destination:** Existing CL-007 open claim in 02_CRYPTOGRAPHY/SHA256d/ISR01_CLAIM_REGISTER.csv; no claim status upgrade unless acceptance criteria and independent review are met.  
**Negative-results disposition and archive destination:** 10_RESEARCH_NEGATIVES/NEGATIVE_RESULTS_REGISTER.csv; only if appropriate. UNKNOWN remains INCONCLUSIVE; do not add a false scientific negative.  
**Model/version lineage destination:** Existing fixed 64-round global two-state query model R1; parent model linked above. No model revision.  
**Output/log/artifact paths:** 05_VALIDATION/CL007_64R_GLOBAL_QUERY_5MIN_PREREGISTRATION_R1.md; build/cl007-64r-injectivity/; GitHub Actions run/artifact record.  
**Artifact SHA-256 after execution or NOT_RECORDED before execution:** NOT_RECORDED — no artifact exists before execution.  
**Independent reviewer / independence requirement:** NOT_PERFORMED at preregistration. Independent mathematical review remains required for any positive injectivity/collision claim.