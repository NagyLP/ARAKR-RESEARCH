# ARAKR Experiment Preregistration Template — R1

Copy and complete this document before running any new experiment. Store the completed copy under 05_VALIDATION/ using a unique stable filename. The preregistration commit must precede the experiment execution. CONFIRMATORY and EXPLORATORY experiments both require this record; EXPLORATORY is explicitly not confirmatory.

Do not put the observed result into the preregistration before execution. After execution, append a dated immutable result record or link to a new result file; do not rewrite the frozen preregistration.

## Identity and classification

**Experiment ID:**  
**Experiment class:** CONFIRMATORY or EXPLORATORY  
**Research cycle stage:** initial Test / post-refinement Test / independent replication / other (specify)  
**Date/time (UTC or explicit timezone):**  
**Responsible researcher:**  
**Authorization and phase-lock check:**  
**Research line and claim ID(s):**  
**Status before execution:** PREREGISTERED / EXPLORATORY_PREREGISTERED

## Research question and model lineage

**Research question / falsifiable claim:**  
**Hypothesis and version:**  
**Parent model ID:** ROOT / INITIAL_MODEL for a first model; otherwise exact parent ID/version  
**Model/specification ID and version:**  
**Equations, variables, units and conventions:**  
**Assumptions, domain and exclusions:**  
**Pattern currently inferred from the data:**  
**Alternative interpretations to be tested:**  
**Original evidence IDs that must remain linked:**  
**Expected model change, if this is a refinement:**  

## Data provenance and separation

**Data source and provenance:**  
**Development/refinement data IDs and SHA-256:**  
**Validation data IDs and SHA-256:**  
**Post-refinement holdout/external data IDs and SHA-256:**  
**Data overlap/leakage statement:**  
**Duplicate/near-duplicate/derived-data leakage check:**  
**NOT_APPLICABLE rationale for data split, if relevant:**  

For data-driven confirmatory tests, identify stable sample IDs and show that the holdout set was not used for fitting, pattern selection or refinement. Once a holdout result informs a later refinement, the data is consumed and must not serve as the next fresh holdout. For formal mathematical/exhaustive work, state why empirical splits do not apply and name the substitute controls (independent derivation, independent implementation, exhaustive domain, alternate oracle/encoding or boundary tests).

## Initial and post-refinement test plan

**Initial tests, including differential/reference tests where applicable:**  
**Post-refinement tests on fresh/holdout data or justified substitute:**  
**Regression, boundary and invalid-input tests:**  
**Independent implementation/oracle and comparison method:**  
**Metrics, tolerances, measurement resolution and statistical power (if empirical):**  
**Exact tested domain and excluded cases:**  

The first Test stage must be executed before critique/refinement. After reinterpretation and refinement, the new candidate receives a separately identified Newer Test. Differential checks belong in the first Test stage whenever applicable; they are repeated after refinement as regression controls but do not replace fresh holdout/external evidence.

## Acceptance, rejection and stop conditions

**Acceptance criteria:**  
**Rejection criteria:**  
**Stop conditions and technical-failure classification:**  
**Rules for UNKNOWN, timeout, missing data and failed reproduction:**  
**What result would falsify the stated claim:**  
**What the result will not establish:**  

## Reproducibility and environment

**Exact command/procedure:**  
**Random seed(s) or deterministic-input declaration:**  
**Runtime environment and hardware:**  
**Compiler/interpreter and exact version:**  
**Dependencies and exact versions:**  
**Source commit:**  
**Intended implementation commit or NOT_YET_CREATED:**  
**Expected outputs and oracle:**  
**Complete log destination:**  
**Artifact destination and SHA-256 plan:**  

## Evidence graph and archive plan

**Evidence graph node IDs:**  
**Planned edges (DERIVED_FROM / IMPLEMENTED_BY / TESTED_BY / EXECUTED_IN / PRODUCED / REVIEWED_BY / other):**  
**Claim register destination:**  
**Negative-results disposition and archive destination:**  
**Model/version lineage destination:**  
**Output/log/artifact paths:**  
**Artifact SHA-256 after execution or NOT_RECORDED before execution:**  
**Independent reviewer / independence requirement:**  

## Execution addendum — fill only after the run

**Actual source and implementation commits:**  
**Run/workflow ID and direct URL:**  
**Exact command and exit status:**  
**Actual runtime environment and dependencies:**  
**Observed output versus preregistered criteria:**  
**Deviations, exclusions and failed attempts:**  
**Artifact paths and SHA-256:**  
**Disposition:** SCIENTIFIC_RESULT / TECHNICAL_FAILURE / INCONCLUSIVE / NOT_A_RESULT  
**Result type:** NR-01..NR-07 or NOT_APPLICABLE  
**Reproduction status:** NOT_RUN / PASS / FAIL / BLOCKED / PARTIAL  
**Independent reviewer and review decision:**  
**Bounded interpretation and limitations:**  
**Next cycle: new pattern/reinterpretation, refinement or stop:**  

Never replace an earlier experiment record with a corrected result. Create a new experiment/model version and link it to the parent and original evidence.