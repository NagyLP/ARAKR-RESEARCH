# Research Negative-Results Archive

**Archive ID:** ARAKR-RESEARCH-NEGATIVES-R1  
**Created:** 2026-12-13 (Europe/Budapest)  
**Status:** REGISTER OPEN — thirteen INCONCLUSIVE solver-query records and four NR-01 scientific counterexamples (CL-022/CL-024 plus two additional solver-discovered witnesses), all REVIEW_PENDING; zero ACCEPTED_IN_SCOPE records.  
**Governance:** MANDATORY under Kapitány instruction (2026-12-13). This is the single canonical archive; do not create a parallel register.  
**Rule:** [00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md](https://github.com/NagyLP/ARAKR-RESEARCH/blob/master/00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md).

## 1. Purpose

This archive preserves results that do not support, or contradict, a research hypothesis. It prevents failed experiments, code defects and infrastructure problems from being silently removed when a later implementation is corrected.

A negative result is not automatically a failed test. The archive records what the evidence says, within the exact model, assumptions, parameter domain, initial conditions, measurement procedure and source revision that were actually examined.

## 2. Result types

| Code | Type | Meaning |
|---|---|---|
| NR-01 | Mathematical counterexample | A concrete case falsifies a stated mathematical claim under its declared assumptions. |
| NR-02 | Numerical/model failure | A specified numerical model fails a preregistered condition in the tested domain; the implementation and method must first be checked. |
| NR-03 | Reproducibility failure | A documented result cannot be reproduced under the declared procedure or a declared replication environment. This is not automatically evidence against the underlying scientific hypothesis. |
| NR-04 | Empirical null result | The preregistered effect was not detected at the stated sensitivity, statistical power and measurement threshold. This does not prove that the effect is absent. |
| NR-05 | Stability failure | The tested model is not stable under the stated parameter domain, initial conditions and stability definition. It does not imply instability for all domains. |
| NR-06 | Security failure | A defined security requirement or threat-model acceptance criterion is violated by an evidenced attack or counterexample. Do not generalize beyond the tested claim. |
| NR-07 | Hypothesis rejection | The original hypothesis is rejected within its preregistered scope because the acceptance criterion was not met or a valid counterexample was established. |

A record may carry more than one type code, but it must name one primary result type and explain any secondary labels.

## 3. Separate scientific outcomes from technical failures

Every attempted experiment must receive one of these dispositions:

- **SCIENTIFIC_RESULT:** the method and implementation passed quality controls and the observation bears on the stated hypothesis.
- **TECHNICAL_FAILURE:** implementation defect, dependency/import error, invalid input, corrupted artifact, infrastructure outage, measurement setup failure or other execution problem prevented a valid test.
- **INCONCLUSIVE:** the test executed, but the result cannot distinguish the hypothesis from alternatives because the model, data, method, power, precision or assumptions are insufficient.
- **NOT_A_RESULT:** a planned, illustrative or abandoned example that was not executed.

Examples:

- A deterministic overflow caused by a code bug is TECHNICAL_FAILURE until the model is independently checked; it is not automatically a scientific instability result.
- A correctly implemented model that diverges in a preregistered parameter range may support NR-02 and NR-05 for that range.
- Failure to reproduce an output after changing the implementation, parameters or environment is not a like-for-like replication.
- A nonsignificant empirical estimate is not an NR-04 result without the measurement sensitivity, power, uncertainty interval and preregistered decision threshold.

Technical failures must still be logged in their ordinary CI/defect records. They must not be relabelled as scientific disproof.

## 4. Registration requirements

Before execution, record:

1. Record ID, research line, hypothesis ID and exact hypothesis version.
2. The claim being tested and the acceptance/rejection criterion fixed before observing the result.
3. Model/specification version, assumptions, units and domain.
4. Parameter ranges, initial conditions, boundary conditions and input data.
5. Planned method, command, random seed, runtime environment and required dependencies.
6. Source commit and implementation commit.
7. Expected outputs, measurement resolution, statistical power or exact mathematical oracle as applicable.
8. Stop conditions and rules for classifying technical failures.

After execution, add:

1. Run/workflow identifier and exact source commit actually tested.
2. Complete stdout/stderr or exact result log, exit status and artifact paths/checksums.
3. Observed result versus the preregistered criterion.
4. Deviations, exclusions, failed runs and any changed conditions.
5. Result type NR-01..NR-07 and disposition SCIENTIFIC_RESULT / TECHNICAL_FAILURE / INCONCLUSIVE / NOT_A_RESULT.
6. Reproduction instructions and replication result.
7. Reviewer identity, independence statement, review decision and limitations.
8. Next action. A revised model must receive a new version and a new hypothesis/record; the original negative evidence is retained.

No record may claim a universal theorem from a finite parameter sweep or a general security break from a reduced-round free-start result.

## 5. Register and templates

- Register: NEGATIVE_RESULTS_REGISTER.csv. It currently contains thirteen INCONCLUSIVE_SOLVER_QUERY execution records and four NR-01 SCIENTIFIC_RESULT records (CL-022 and CL-024, including two additional solver-discovered witnesses), each bounded to a reduced-round free-start compression map and each REVIEW_PENDING for independent mathematical review. Do not describe the register as header-only.
- Template: NEGATIVE_RESULT_TEMPLATE.md.
- Illustrative sample: examples/EXAMPLE_GI-NR-001_NOT_EXECUTED.md. This file is explicitly not an executed GI experiment and is not included in the register.

The illustrative sample must never be cited as evidence that GI R1 was tested or failed.

## 7. Current inconclusive records — original master run #49064724649 and post-PR #120 repeat

The six original CSV entries are the first execution-history records from master run #49064724649: direct fixed-target r=1, bidirectional fixed-target r=1 midpoint m0, direct fixed-target r=2, bidirectional fixed-target r=2 midpoint m1, the preregistered r=3 T3-constrained query, and the preregistered full 64-round fixed-padded-abc two-state query. They are not accepted scientific negative results. The r=1/r=2 fixed-target controls did not have separate preregistration records; they are marked as exploratory controls and constitute a process gap. The r=3 and 64-round queries have separate preregistrations. All six original queries returned UNKNOWN/timeout; none returned UNSAT.

The post-PR #120 master rerun [#49142546438](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438) repeated these same four fixed-target controls and the r=3 / complete fixed-schedule 64-round queries; all six again returned UNKNOWN/timeout. The repeated executions are documented in `00_COMMAND/COMMAND_LOG.md` and `05_VALIDATION/CL007_64R_GLOBAL_QUERY_EXECUTION_REPORT_R1.md`; the original CSV rows remain intact with their original run ID and source revision. The same run reproduced the bounded r=1/r=2 free-start reduced-round collision witnesses; those positive witnesses belong in the CL-007 results archive, not in this negative/inconclusive register.

## 6. Status discipline

Use separate statuses:

- DRAFT — incomplete record; no execution claim.
- PREREGISTERED — claim, domain and acceptance criteria frozen before execution.
- EXECUTED — run completed and output archived; interpretation not yet accepted.
- REVIEW_PENDING — execution record complete, independent review outstanding.
- ACCEPTED_IN_SCOPE — evidence supports the bounded negative-result statement.
- REJECTED — record failed its own evidence/quality acceptance gate.
- INCONCLUSIVE — executed but does not support a reliable positive or negative conclusion.
- TECHNICAL_FAILURE — no scientific conclusion is drawn from the failed run.

A later correction may supersede a defective implementation, but it must not delete the original log or retroactively turn a technical failure into a scientific result.


## 8. NR-01 — bounded CL-007 mathematical counterexamples

### CL-022 — one-round compression

**Disposition:** SCIENTIFIC_RESULT; **status:** REVIEW_PENDING; **type:** NR-01.  
**Bounded statement:** for the fixed real SHA-256 constants/message word K0=0x428a2f98 and W0=0x61626380, the one-round free-start feed-forward map C(H)=H+R_W0,K0(H) has two distinct 256-bit chaining states with the same output.

Evidence: the execution report, one-round probe, its regression tests, claim-register CL-022/CL-023 and the corresponding nodes/edges in 11_EVIDENCE_GRAPH/. The report records a bounded 2^18 birthday search and eight valid pairs. Original campaign Run ID, raw log and artifact SHA-256 are NOT_RECORDED in the canonical record. CI #49142546438 is a later witness/regression check, not the original discovery run.

### CL-024 — two-round compression

**Disposition:** SCIENTIFIC_RESULT; **status:** REVIEW_PENDING; **type:** NR-01.  
**Bounded statement:** for fixed K0=0x428a2f98, K1=0x71374491, W0=0x61626380 and W1=0, the two-round free-start feed-forward map has two distinct 256-bit chaining states with the same eight-word output.

Evidence: the two-round probe, its tests, claim-register CL-024/CL-025, PR #76 historical description and the corresponding nodes/edges in 11_EVIDENCE_GRAPH/. PR #76 reports a 65,536-lane distinguished-point rho search with 3.733e9 evaluations and a plain-Python cross-check. The original campaign Run ID, raw log, exact command and artifact SHA-256 are NOT_RECORDED in the canonical archive. The later CI checks #49142546438 and #49143969289 are witness-regression checks, not a rerun of the original search.

### Scope boundary for both records

These are mathematical counterexamples to injectivity of the specified one-round and two-round reduced maps, with fixed schedules and free-start chaining states. They are **not** collisions of the complete 64-round SHA-256 compression function, are **not** SHA-256 or SHA-256d digest collisions, are **not** preimages and do **not** demonstrate a practical cryptographic attack or general security break. CL-007 for the complete 64-round compression map remains OPEN_NOT_PROVEN. Independent mathematical review is pending for both claims.

The missing original discovery-run metadata is intentionally marked NOT_RECORDED. A later successful regression run must never be substituted for an original search run.


## 9. INCONCLUSIVE — CL-007 complete 64-round query with five-minute timeout

**Record:** CL007-64R-GLOBAL-5MIN-20261213  
**Disposition:** INCONCLUSIVE; **primary result type:** INCONCLUSIVE_SOLVER_QUERY; **status:** REVIEW_PENDING.

The complete 512-bit global two-state query for the free-start 64-round compression map under one fixed padded-abc schedule was rerun with Z3 timeout 300,000 ms. It returned UNKNOWN with reason_unknown=timeout after 304,267.892 ms wrapper-call elapsed time. The complete-domain marker remained true. No SAT collision witness and no UNSAT injectivity proof were produced.

The query formula was unchanged from the 60-second baseline: formula SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa. This five-minute run therefore adds solver-runtime evidence, not a new mathematical conclusion. The ZIP artifact #16692358980 (111,689 bytes) was downloaded and locally rehashed; its SHA-256 matches GitHub's digest 2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4. The SMT-LIB member digest was also independently recomputed and matches JSON/manifest.

CL-007 remains OPEN_NOT_PROVEN. The result does not imply injectivity, non-injectivity, a SHA-256/SHA-256d digest collision, preimage or practical security break. Any later attempt needs its own preregistration and a justified solver-strategy or encoding change; a further timeout increase is not automatic.


## 9. Unified-fiber branch repeat — 2026-12-13

Run #49164341506, implementation commit f7153f0ae4da052b34d7030809af9b278e943f00, added four target-specific direct/midpoint repeats (r1/r2), a repeat of the r3 T3-constrained query and a 60-second repeat of the unrestricted r64 fixed-schedule two-state query. All six returned UNKNOWN/timeout and remain INCONCLUSIVE; none returned UNSAT. Exact formula hashes, elapsed times, scope and artifact checksums are recorded in the six appended CSV rows.

The same run found an additional r1 T3 collision in 40.192 ms and an additional r2 T3 collision in 5,885.122 ms. Both witnesses passed the separate Python round implementation and the Z3 BitVec forward model. They are additional bounded NR-01 witnesses for existing claims CL-022 and CL-024, not full SHA-256 compression collisions. Both remain REVIEW_PENDING for independent mathematical review.

The complete r64 query returned UNKNOWN/timeout at 64,280.412 ms with complete_domain_query=true and the unchanged formula hash c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa. This is inconclusive, not evidence for injectivity or non-injectivity.
