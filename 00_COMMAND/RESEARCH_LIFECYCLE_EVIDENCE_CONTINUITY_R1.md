# ARAKR Research Lifecycle and Evidence Continuity — R1

**Rule ID:** ARAKR-RULE-LIFECYCLE-001  
**Status:** MANDATORY  
**Authority:** Kapitány's research-cycle instruction, 2026-12-13  
**Applies to:** every new research model, mathematical derivation, implementation, experiment, benchmark, validation and scientific claim.  
**Canonical companion rules:** RESEARCH_DISCIPLINE_STANDARD_R1.md; RESEARCH_NEGATIVE_RESULTS_RULE.md.

## 1. Mandatory research cycle

The complete cycle is:

**Adat → Mintázat → Modell → Teszt → Kritika → Új Mintázat (újraértelmezés) → Finomítás → Újabb Teszt → Új modell.**

No stage may be silently omitted. If a stage is not applicable (for example, an empirical data split in a purely symbolic proof), the preregistration must state NOT_APPLICABLE, explain why, and identify the substitute control.

1. **Adat:** identify original data, source, provenance, immutable identifier or digest, exclusions, units and licensing/collection conditions.
2. **Mintázat:** record observed structure separately from interpretation. Do not write a model assumption as an observed fact.
3. **Modell:** freeze model/specification ID and version, equations, variables, units, conventions, assumptions, domain and intended claim.
4. **Teszt:** run the initial preregistered tests. Include differential / independent-implementation comparison wherever two implementations or an authoritative oracle can reasonably be used. Also include boundary, invalid-input, regression and property tests applicable to the claim.
5. **Kritika:** compare actual output with acceptance/rejection criteria; inspect alternatives, confounders, implementation defects, model misspecification, measurement limits and counterexamples.
6. **Új Mintázat (újraértelmezés):** explicitly record what the critique changes in the interpretation of the original data. Preserve competing interpretations and the evidence supporting each.
7. **Finomítás:** create a new model/specification version. Record the parent model ID, changed assumptions/equations/parameters, reason for each change and exact evidence that motivated it. Never overwrite the previous model or its evidence.
8. **Újabb Teszt:** test the refined candidate against the frozen criteria and, where applicable, previously unused holdout or external data. Repeat required differential and regression checks; they do not replace the fresh-data test.
9. **Új modell:** issue a new versioned model record with its test disposition, complete evidence links, limitations and next action. A test failure or UNKNOWN result does not become an accepted model merely because the cycle completed.

## 2. Data separation and leakage control

For empirical or data-driven work, identify data by stable sample IDs and, where practical, content hashes:

- D_dev: data permitted for pattern discovery, fitting and refinement.
- D_val: data used for iterative validation and model selection.
- D_holdout: data withheld from model construction and refinement until the candidate version is frozen.

For a confirmatory post-refinement test, require:

\[
D_{holdout} \cap D_{dev}=\varnothing,
\qquad
D_{holdout} \cap D_{val}=\varnothing
\]

at the declared sample-identity level. Also record duplicate, near-duplicate and derived-data leakage checks where relevant. A digest proves byte identity, not statistical independence.

The holdout is not a permanent source of fresh evidence after it has been inspected. If its result influences the next refinement, that data becomes development/validation evidence for subsequent iterations. A later confirmatory test then requires a newly reserved holdout or an independently sourced external dataset. Do not reuse a consumed holdout under a new filename.

For mathematical or exhaustive computational work where train/validation/holdout partitions are not meaningful, preregister the exact domain and use independent derivations, independently implemented forward checks, alternate encodings/oracles, boundary cases or exhaustive enumeration as applicable. Explain why a holdout split is inapplicable.

## 3. Mathematical representation of the lifecycle

Let k index a model iteration. The cycle is represented by:

\[
P_k = \Pi(D_k, A_k)
\]

\[
M_k = \mathcal{M}(P_k,D_{dev,k};\theta_k)
\]

\[
T_k = \mathcal{E}(M_k,D_{test,k},Q_k)
\]

\[
C_k = \mathcal{C}(T_k,M_k,P_k,A_k)
\]

\[
P_{k+1}=\mathcal{R}(P_k,C_k,E_{\leq k})
\]

\[
M_k^*=\mathcal{F}(M_k,P_{k+1},D_{dev,k};\theta_k,\Delta_k)
\]

\[
T_k^*=\mathcal{E}(M_k^*,D_{holdout,k+1},Q_{k+1})
\]

\[
M_{k+1}=\mathcal{V}(M_k^*,T_k^*,G_{k+1})
\]

where:

- D_k is the identified input/evidence set; A_k is the declared assumption set.
- P_k is a versioned pattern/interpretation record.
- M_k is an immutable model version; theta_k contains declared parameters.
- T_k is the initial test result; Q_k is the preregistered test protocol.
- C_k is the critique record, including failed alternatives and uncertainty.
- E_(<=k) is the evidence available before the new interpretation.
- M_k* is the refined candidate; Delta_k is the explicit change set.
- T_k* is the post-refinement test result on fresh/held-out evidence where applicable.
- G_(k+1) is the updated evidence graph; V issues the versioned model record and disposition.

This is a process model, not a claim that the operators are numerically defined or that a model is scientifically true. Each operator must be instantiated by the relevant research track. The original ARAKR/GI dynamical equations remain separately governed and must not be inferred from, replaced by or silently identified with this workflow model.

## 4. Invariants

**I-1 — Evidence preservation.** Every model version retains references to its original input evidence and predecessor. Refinement adds evidence; it does not erase or rewrite the historical basis.

**I-2 — Lineage.** Every refined model has exactly one declared parent version (or an explicit multi-parent list), a change set and a reasoned link to the critique that motivated it.

**I-3 — Test separation.** Initial tests are executed before critique/refinement. Post-refinement tests are separately identified. A regression test on reused data is not a fresh holdout test.

**I-4 — No leakage.** Holdout identifiers are not used in fitting/refinement before the candidate is frozen. If a holdout influences refinement, it is consumed and must be replaced for a later confirmatory test.

**I-5 — Bounded conclusion.** Acceptance applies only to the preregistered model, domain, assumptions, data, method and decision threshold. UNKNOWN, timeout, technical failure and missing artifacts remain distinct outcomes.

**I-6 — Immutable record.** New hypotheses, patterns, specifications and model versions receive new IDs. Earlier records remain addressable.

## 5. Central Evidence Graph

The canonical cross-track evidence graph is 11_EVIDENCE_GRAPH/. Each material claim must be traceable by typed nodes and explicit edges to the available original data, mathematical derivation/specification, implementation, tests, execution run, output artifacts and review. Use stable IDs; never infer missing run IDs or checksums. Missing evidence is represented as NOT_RECORDED, not fabricated.

Minimum useful node types: CLAIM, DATA, PATTERN, MODEL, DERIVATION, IMPLEMENTATION, TEST, RUN, ARTIFACT, REVIEW and PR_HISTORY. Minimum relationships include DERIVED_FROM, INTERPRETS, REFINES, IMPLEMENTED_BY, TESTED_BY, EXECUTED_IN, PRODUCED, REVIEWED_BY and SUPERSEDES.

Every accepted claim must have a complete evidence path appropriate to its claim type. If a path component does not apply or is unavailable, state that explicitly and keep the acceptance/review gate open where the gap is material.

## 6. Preregistration and CI

Every new experiment — confirmatory or exploratory — requires a timestamped, version-controlled preregistration before execution. Exploratory means the claim is not confirmatory; it does not mean undocumented or exempt from method, scope, data provenance, stop conditions or evidence preservation.

The canonical template is docs/EXPERIMENT_TEMPLATE.md. The pull-request body must link the experiment class, preregistration ID/file and evidence-graph node IDs. The Research discipline workflow validates required fields, the referenced preregistration document and graph-node references when research implementation/data/test artifacts change.

CI validates structural completeness and traceability. It cannot determine whether a scientific interpretation is correct, whether two datasets are statistically independent, or whether a human reviewer is competent. Those remain explicit research/review gates.

## 7. Relationship to existing phase locks

This lifecycle is a governance rule only. It does not open SHA-03, authorize ARAKR training, create/activate agents or accept the final architecture. MASTER-R1 authority and all existing phase locks remain in force.

## 8. Pattern-derived solver restrictions

A pattern discovered in data, traces, state differences or solver models is initially an observation, not an automatically valid formula constraint. Before any new pattern narrows a search domain, create a separately identifiable mathematical claim and record:
- the exact function and complete domain/codomain;
- arithmetic, parameter and schedule conventions;
- whether the claim is necessary, sufficient or an equivalence;
- the full derivation and implication direction;
- counterexample/boundary checks and an independent implementation check where applicable;
- review status and known limitations.

Only a proven necessary condition may be used to exclude candidates from a complete search in its declared scope. A sufficient condition may guide witness construction but cannot be treated as necessary. Sample agreement and solver outcomes do not replace this proof gate. A new pattern that fails the gate may be retained as a diagnostic or hypothesis, but it must not constrain the accepted solver domain.

This authorization adds a research-method rule only. It does not change phase locks or final-architecture authority.
