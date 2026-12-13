# Mandatory Research Negative-Results Rule — R1

**Rule ID:** ARAKR-RULE-NEGATIVE-001  
**Authority:** Kapitány — explicit instruction, 2026-12-13  
**Applies to:** all ARAKR research tracks, experiments, implementations, tests, measurements, solver runs and independent replications.  
**Canonical archive:** 10_RESEARCH_NEGATIVES/  
**Status:** MANDATORY.

## 1. Governing instruction

The existing 10_RESEARCH_NEGATIVES/ archive is the single authoritative repository for negative results, null results, counterexamples, hypothesis rejection and the classification of failed or inconclusive attempts.

Do not create a second negative-results archive, parallel register or competing record template. All relevant material must be added to or linked from the existing archive.

Canonical files:

- 10_RESEARCH_NEGATIVES/README.md
- 10_RESEARCH_NEGATIVES/NEGATIVE_RESULTS_REGISTER.csv
- 10_RESEARCH_NEGATIVES/NEGATIVE_RESULT_TEMPLATE.md
- 10_RESEARCH_NEGATIVES/examples/EXAMPLE_GI-NR-001_NOT_EXECUTED.md

The GI-NR-001 example remains EXAMPLE_ONLY_NOT_REGISTERED / NOT_A_RESULT. It is not evidence that a GI experiment was executed. At the 2026-12-13 CL-007 unified-fiber update, the register contains thirteen INCONCLUSIVE_SOLVER_QUERY records and four NR-01 SCIENTIFIC_RESULT records (CL-022 and CL-024, including two additional solver-discovered witnesses), all REVIEW_PENDING for independent mathematical review.

## 2. Result type and disposition are separate fields

Every attempted experiment must receive exactly one primary disposition:

- SCIENTIFIC_RESULT — the method and implementation passed quality controls and the observation bears on the stated hypothesis. This includes positive or negative scientific evidence, within the tested scope.
- TECHNICAL_FAILURE — an implementation defect, dependency/import error, invalid input, corrupted artifact, infrastructure outage, measurement setup failure or other technical problem prevented a valid test.
- INCONCLUSIVE — the run executed, but the result cannot distinguish the hypothesis from alternatives because the model, data, method, power, precision or assumptions are insufficient.
- NOT_A_RESULT — a planned, illustrative or abandoned example that was not executed.

For a scientific negative result, additionally select one primary NR-01 through NR-07 type from the canonical archive. Secondary type labels may be added with an explanation.

A technical failure is not automatically a scientific negative result. Do not convert a failed command, solver timeout, missing dependency, invalid formula, CI outage or programming defect into a mathematical counterexample or hypothesis rejection.

An SMT/bit-vector result of UNKNOWN remains UNKNOWN at the solver layer. Its research disposition must be assessed separately; timeout alone does not establish injectivity, non-injectivity, uniqueness or ambiguity.

## 3. Mandatory preregistration and post-run record

Every new experiment, confirmatory or exploratory, must use docs/EXPERIMENT_TEMPLATE.md before execution. Apply the full cycle in 00_COMMAND/RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md. The initial Test phase includes differential/reference checks where applicable; after reinterpretation and refinement, run a separately identified post-refinement test using fresh holdout/external evidence where applicable. A consumed holdout cannot be reused as fresh evidence.

Before an experiment, freeze the exact claim, model/specification version, acceptance and rejection criteria, assumptions, domain, parameters, initial/boundary conditions, method, command, random seed, runtime environment and dependencies.

After execution, preserve at minimum:

1. Exact repository-relative file paths and full GitHub URLs for the implementation, tests, specification and artifacts.
2. Source commit and implementation commit actually executed.
3. Workflow/run ID and direct run URL, where CI was used.
4. Exact command, exit code, runtime/toolchain and dependency versions.
5. Complete stdout/stderr or immutable log path; artifact paths and SHA-256 checksums.
6. Observed result, preregistered criterion, deviations, exclusions and failed attempts.
7. Primary/secondary NR type where applicable, one disposition, bounded interpretation, limitations and next action.
8. Reviewer identity, independence statement and review evidence; otherwise explicitly PENDING / NOT_PERFORMED.

Use complete repository paths, not shortened or ambiguous filenames. A reader must be able to navigate from the record to the exact source, test, commit, run, log and artifact without inferring which revision was used.

## 4. Preservation and correction

- Never delete, overwrite or silently replace a failed run, counterexample, rejected candidate, null result or negative record.
- A corrected implementation gets a new commit and a new run. Preserve the original defect and run log.
- A materially changed model or hypothesis receives a new version and a new linked record. It does not retroactively alter the old result.
- Keep technical failures in the defect/CI history even when they do not qualify as scientific negative results.
- Never generalize a finite parameter sweep, toy-model result or reduced-round free-start counterexample into an unrestricted theorem or a general cryptographic break.

## 5. Evidence and acceptance

Use the status and evidence labels defined by the canonical archive and 05_VALIDATION/README.md. Link each material claim and experiment through 11_EVIDENCE_GRAPH/EVIDENCE_NODES.csv and EVIDENCE_EDGES.csv. Distinguish specification, derivation, implementation, local execution, CI execution, independent replication and independent review.

A record is not ACCEPTED_IN_SCOPE merely because a test or solver returned a result. Its exact assumptions, model encoding, complete domain, evidence and interpretation must pass the archive's quality and review requirements.

Independent review remains independent only when the reviewer has not authored the implementation or relied solely on the same execution output.

## 6. Governance boundary

This rule records the Kapitány's instruction to use the existing archive. It does not open a research phase, authorize SHA-03, authorize ARAKR training, create/activate agents, or accept a final architecture. Existing phase locks and reviewer permissions remain unchanged.

Authoritative location: 00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md.  
Operational archive: 10_RESEARCH_NEGATIVES/.
