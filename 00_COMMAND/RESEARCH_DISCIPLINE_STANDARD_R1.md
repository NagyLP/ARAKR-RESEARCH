# ARAKR Research Discipline Standard — R1

**Rule ID:** ARAKR-RULE-DISCIPLINE-001  
**Status:** MANDATORY  
**Authority:** Kapitány; recorded implementation authorization 2026-12-13  
**Applies to:** every research track, source change, mathematical derivation, experiment, benchmark, validation, archive, CI workflow, documentation change and agent contribution.  
**Integration branch:** master

## 1. Governing principles

1. Evidence outranks narrative. A result is only as broad as its exact model, assumptions, domain, input, source revision and validated procedure.
2. Preserve uncertainty. UNKNOWN, timeout, missing evidence and failed reproduction must never be translated into UNSAT, proof, disproof or success.
3. Separate source fact, derivation, executed test, independent reproduction, independent review, hypothesis, proposal and unresolved question.
4. Never silently replace a failed implementation, result, artifact or historical record. Corrections are additive and traceable.
5. The Kapitány retains all governance rights specified by MASTER-R1. This rule does not unlock SHA-03, authorize ARAKR training, create/activate agents or accept a final architecture.

## 2. Research lifecycle — mandatory order

**Binding full cycle:** Adat → Mintázat → Modell → Teszt → Kritika → Új Mintázat (újraértelmezés) → Finomítás → Újabb Teszt → Új modell. This is mandatory for each new model iteration. The operational definition, mathematical process model, data-leakage rules and evidence-continuity invariants are specified in 00_COMMAND/RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md; that rule is normative, not an optional description.

### Gate A — authorization and scope

Before work begins, identify the research question, work-package owner, permitted phase, expected outputs and relevant phase locks. The assistant must not infer authorization from a branch, issue, CI result, old instruction or agent profile.

### Gate B — preregistration before execution

For a research experiment, freeze the following before observing its outcome:

- Exact falsifiable claim and hypothesis/version.
- Specification/model version, mathematical definitions, units, conventions and assumptions.
- Full tested domain, input data, parameter ranges, initial/boundary conditions and exclusions.
- Acceptance and rejection criteria, stop conditions and classification of technical failures.
- Algorithm/solver/measurement method, exact command, random seed, runtime environment and dependency versions.
- Expected output, oracle or measurement resolution; statistical power/uncertainty when empirical.
- Source commit, intended implementation revision and artifact/log locations.
- Development, iterative-validation and post-refinement holdout/external data IDs and hashes, plus an explicit leakage/overlap statement; for formal work where splits do not apply, a reasoned NOT_APPLICABLE statement and substitute independent controls.
- Parent model ID/version, original evidence IDs, planned pattern reinterpretation record and reserved evidence-graph node IDs.

Exploratory work that cannot be preregistered must be labelled EXPLORATORY / NOT CONFIRMATORY before execution. It cannot later be described as a preregistered confirmation.

### Gate C — isolated Git work

- master is the integration branch. Do not write to it directly.
- Start every task branch from the current master HEAD observed immediately before branch creation.
- Use one coherent purpose per branch and PR. Do not combine independent research, governance, implementation and documentation objectives merely to reduce PR count.
- Allowed branch prefixes: research/, docs/, fix/, governance/, ci/, build/, test/, audit/, archive/.
- Do not merge another PR, master, or a sibling work branch into a PR branch. A PR branch containing a new merge commit fails the discipline gate.
- Do not stack competing/superseded PRs for the same work package. Close or explicitly supersede the old PR before opening its replacement; record what evidence was carried forward.
- Before a PR is opened and again before merge, its head must contain the current master tip as an ancestor. If it is stale, update the unmerged work branch only by rebasing it onto the current master, or create a fresh branch from current master and cherry-pick only the intended commits. Never rebase or rewrite an already merged integration history.
- Repository configuration currently disables GitHub's rebase-merge method. That does not prohibit a local rebase of an unmerged feature branch. Use the repository's enabled merge method only after the checks pass; prefer a single-purpose squash when supported, otherwise a reviewed merge commit.
- Record the actual resulting merge commit and its parent graph. Never infer the merge method from the button or request.

### Gate D — implementation and testing

- The initial Test phase occurs before critique/refinement and includes differential or cross-implementation/reference-oracle tests wherever applicable. A post-refinement test is a separate required stage; it repeats regression/differential controls and uses a previously unused holdout or external data where applicable. A reused regression dataset cannot be relabelled as fresh holdout evidence.
- If holdout results are used to refine the model, that holdout is consumed; a later confirmatory iteration must reserve fresh evidence.
- Make the smallest change that answers the stated task.
- Add a regression test for every corrected defect where practical. Tests must fail against the defective behavior and pass against the correction.
- Run the full applicable test suite, not only the new test. For source changes, run the full relevant CI matrix. For cryptographic, numerical or scientific claims, also verify boundary conditions, invalid inputs, alternative implementations and exact scope.
- Do not weaken, skip, delete, quarantine or reduce tests to obtain a green CI result. A test exclusion requires a separate documented defect, owner and approval.
- A green CI run proves only that the recorded workflow steps passed. It does not certify a theorem, security property, physical model or scientific interpretation.
- For numerical and solver work, retain the exact formula, status, reason, solver/tool version, elapsed-time definition, input scope and raw output. Do not equate wrapper elapsed time with solver CPU/search time unless measured separately.

### Gate E — evidence and result classification

Use the repository's evidence labels:

- SOURCE_FACT — directly established by pinned source code or specification.
- DERIVATION — mathematical reasoning with assumptions and complete steps.
- EXECUTED_TEST — command actually ran and its output is archived.
- INDEPENDENTLY_REPRODUCED — a separately executed implementation or environment reproduced the bounded result.
- INDEPENDENTLY_REVIEWED — a reviewer who did not author the relevant work examined the derivation/implementation and issued a recorded decision.
- HYPOTHESIS, PROPOSED_ARCHITECTURE, OPEN_QUESTION — not established facts.

Every attempt receives exactly one disposition: SCIENTIFIC_RESULT, TECHNICAL_FAILURE, INCONCLUSIVE, or NOT_A_RESULT. The canonical negative-results archive is 10_RESEARCH_NEGATIVES/; do not create a parallel register. An INCONCLUSIVE solver timeout is not an NR-01…NR-07 scientific negative result, but it must still be registered there as an inconclusive execution record.

For each result, preserve the exact source and implementation commits, run ID and URL, command, exit code, environment, dependencies, complete log, artifact paths, artifact SHA-256, formula hash(es), observed output, bounded interpretation, limitations, reviewer and next action. Link the claim through the central 11_EVIDENCE_GRAPH node/edge register to its original inputs, model/specification, derivation, implementation, tests, run, artifacts and review. When any field is unavailable, state NOT_RECORDED or NOT_PERFORMED; do not infer it.

### Gate F — review and merge

A PR must have:

- One purpose, exact scope and risk statement.
- Evidence class and bounded claims.
- Source commit and implementation commit (or an explicit reason that one is not applicable).
- Preregistration link for confirmatory research, or an explicit exploratory label.
- Exact tests, commands and completed CI run links.
- Artifact/log integrity data and interpretation limits.
- A disclosure of unresolved failures, conflicts, stale documentation and open review.
- All PR template checklist items completed.

No PR may be merged while the discipline check or any applicable required CI check is failing, pending, skipped, absent or stale. Cryptographic claims, mathematical proofs and claims that change a research conclusion require independent review; ordinary documentation/administrative changes do not become independent scientific certification by being merged.

After merge, verify the PR state, merge commit, current master SHA and post-merge workflows. Synchronize README, project state, command log, result registers and indexes in a distinct, traceable documentation change when needed.

## 3. Reproducibility and hash policy

- Keep the raw SHA-256 of every archived file. It establishes byte-for-byte artifact integrity.
- A serializer-generated formula hash is not automatically a semantic identity. For SMT-LIB generated by Z3, temporary ?xNNN let-binding names may vary between processes. Preserve each original raw formula hash; additionally compare an alpha-normalized form that renames each distinct temporary binder to a deterministic unique name. Never overwrite historical hashes or claim semantic equivalence from hash equality alone.
- A matching normalized serialization is evidence of alpha-equivalent text under that normalization, not an independent proof that the model is correct.
- Record both the raw artifact digest and the formula digest; do not use one in place of the other.

## 4. PR and branch check

The workflow .github/workflows/research-discipline.yml checks the PR title, branch naming, required PR sections, current-base ancestry and absence of merge commits. It also invokes .github/scripts/check_experiment_preregistration.py: research model/data/implementation/test changes require a complete preregistration, an explicit CONFIRMATORY or EXPLORATORY class, and evidence-graph node IDs that exist in the canonical register. The script checks graph CSV referential integrity on every PR. The check is named **Research discipline / enforce**.

**Important host-configuration limitation (observed 2026-12-13):** the active repository ruleset Elsőtiszt currently requires only default-branch creation/deletion restrictions. It does not require pull requests or status checks; the repository owner and GitHub App are listed as always bypass actors. The workflow can report a failed check, but it cannot prevent a privileged bypass until a repository administrator updates the ruleset. To make this gate technically mandatory, configure the ruleset to require PRs and the exact check **Research discipline / enforce** (plus applicable CI checks), require the branch to be up to date, and remove unrestricted always bypass for routine actors. Any emergency bypass must be exceptional, justified and logged. This repository change does not claim that host-level enforcement has already been enabled.

## 5. Current audit anchors

- Audit base: c376b6f327420306e6da6c3c1db6851db32f7eeb (master before this standard's PR).
- Source-bearing CL-007 implementation baseline: fba7bb38c50394d6760ba5377a8fc0558107deca.
- PR history #114–#119 includes stacked documentation integration and stale/superseded branches; see 00_COMMAND/COMMAND_LOG.md.
- CL-007 remains OPEN_NOT_PROVEN; SHA-03 and ARAKR training remain LOCKED.

## 6. Pattern-derived solver restriction gate — Kapitány authorization 2026-12-13

Every new pattern proposed as a solver restriction must first be stated and assessed as a separate mathematical claim before it is allowed to reduce a search domain. The record must declare the exact map, domain, codomain, arithmetic, fixed parameters, assumptions, and whether the statement is necessary or sufficient. It must include a derivation/proof, direction of implication, appropriate boundary or counterexample checks, implementation-equivalence tests, review status and explicit limitations.

A necessary constraint may enter a solver formula only after its necessity is justified for every solution in the declared scope. An observed sample pattern, empirical frequency, regression pass, solver timeout or heuristic is not a universal proof. A sufficient condition must not be misused as a necessary condition. Existing T1-T5/T3 claims retain their recorded review status; this gate does not retroactively grant independent review.

This rule is project-wide. It does not unlock SHA-03 or ARAKR training, activate agents, open a reserved phase or accept a final architecture.
