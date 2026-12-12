# ARAKR Independent Review Queue

This page records externally reviewable work packets. An issue is not an active agent session until GitHub confirms the assignment or a reviewer contributes observable work.

## Open parallel review tracks

### SHA-02 — Bitcoin Core v27.0 Genesis SHA-256d / PoW

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/7
- Suggested custom agent: `sha02-source-auditor`
- Profile file: `.github/agents/sha02-source-auditor.agent.md`
- Scope: independently review the exact pinned source, full CBlockHeader/Serialize/HashWriter/CSHA256 execution, C1/C2/C3 and byte order, PoW integer conversion; the 192-round deterministic trace is archived; review the trace provenance and C++ cross-implementation separately.

### Cryptography — Keccak-f[1600], SHAKE256, TupleHash256

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/4
- Suggested custom agent: `crypto-independent-verifier`
- Profile file: `.github/agents/crypto-independent-verifier.agent.md`
- Scope: separate vetted implementation/library, NIST samples, Keccak lane and round logic, fixed-output TupleHash and security level.

### GI — original recurrences and conditional stability

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/5
- Suggested custom agent: `gi-dynamics-mathematician`
- Profile file: `.github/agents/gi-dynamics-mathematician.agent.md`
- Scope: independent symbolic derivations, dimensional consistency, counterexamples and missing definitions.

### Repository provenance — cross-workstream audit

- Suggested custom agent: `research-archive-auditor`
- Profile file: `.github/agents/research-archive-auditor.agent.md`
- Scope: compare every status claim with commits, file blobs, CI runs and logs.

## Activation status

- Specialist agent profiles: MERGED into `master` via PR #9; available for selection, but not assigned.
- Copilot assignment attempt using GitHub API on Issue #7: no assignment persisted; read-back showed `assignees: null`.
- No Copilot session is currently verified as active.
- GitHub documents Copilot assignment via the issue's **Assignees** UI; select Copilot and then the intended custom profile.
- Copilot cloud-agent availability depends on the user's Copilot plan and repository/account policy settings.

## Review acceptance checklist

- Reviewer/agent identity and tool/model.
- Exact target commit.
- Separate implementation or derivation.
- Exact command/procedure and environment.
- Expected and observed outputs.
- Discrepancies with source line references.
- Reviewer limitations and independence statement.
- Review decision: ACCEPT / REQUEST CHANGES / REJECT / INCONCLUSIVE.
- A separate pull request or signed review record.

## Governance

All review tracks must respect `00_COMMAND/PHASE_LOCKS.md`. Agents cannot unlock SHA-03, begin ARAKR training, create further agents, or accept a final architecture.


## Latest SHA-02 execution update

The full CBlockHeader integration job passed in GitHub Actions run #47560825243, and the combined SHA-02 workflow #47560825249 passed all native and Python jobs. Issue #7 remains valuable for independent review of the source mapping, byte order, SHA-02 constants and remaining 192-round evidence. Full-header integration is no longer an untested item.


## 2026-12-05 21:07 CET — Review queue refresh

- SHA-02 trace task Issue #13 is CLOSED / COMPLETED; the generator, tests, report, metadata and compressed archive are in master.
- SHA-02 C++ cross-implementation is committed through PR #19. GitHub Actions run #47564120245 passed the C++ cross-check job; the log confirms byte-for-byte Python/C++ CSV equality and matching SHA-256 checksums. This is cross-implementation evidence, not a third-party audit.
- Issues #4 (Keccak/SHAKE/TupleHash), #5 (GI mathematics), and #7 (Bitcoin Core SHA-02 source audit) remain OPEN / UNASSIGNED.
- Four specialist Copilot profile definitions exist. No assignment or running session has been verified. Activate from the GitHub issue Assignees UI: select Copilot, then the intended custom profile, subject to plan and repository policy.
- Parallel work should use separate issues, branches, and PRs. Do not have multiple agents edit the same branch or files concurrently.


## 2026-12-05 — SHA-02 C++ cross-check status

GitHub Actions run #47564120245 completed successfully. The `sha02-192-round-cpp-crosscheck` job passed, with exact CSV byte equality and matching SHA-256 checksums. Issue #7 remains open for independent source/consensus review; do not conflate CI cross-check with external audit.


## 2026-12-05 — Repeated CI result on PR #21 head

SHA-02 workflow run #47564294529 passed all five jobs, including the C++ trace cross-check. The Python research suite #47564294561 and separate full-header integration run #47564294535 also passed. Issue #7 remains open for external source/consensus review; CI cross-implementation is not third-party independent verification.


## 2026-12-05 — GI coupled-feedback audit available for independent review

- PR #24 merged: `01_GI_MATHEMATICS/GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`.
- Issue #5 now includes the new candidate closure, spectral-radius argument, and explicit questions for independent review.
- Review remains OPEN / UNASSIGNED. No Copilot agent session is verified active.
- Review boundary: the candidate closure is not the original GI specification; no full original-system stability claim is made.


## 2026-12-05 — GI source reconciliation / Issue #5 review scope

- **Current GI audit:** `01_GI_MATHEMATICS/GI_STATE_SPACE_DIMENSION_AUDIT_R1.md`, master HEAD as of PR #30.
- **Source provenance:** MASTER-R1 handover uses recurrence shorthand without repeating RHS time arguments. The 2026-11-01 reconstruction explicitly uses `Luck(t)` / `R_macro(t)`, but comes from partial UPN material rather than the complete raw Branch.
- **New conditional theorem:** with current-step `R_macro(t)`, non-negative E/D inputs, `alpha,delta>=0`, `beta>0`, `eps2>0`, and `I0>0`; I positivity follows by induction, giving `I_t >= (1+eps2*beta)^t I0`. Reviewer must independently check the induction and assumptions, and separately assess whether same-step indexing is supported by primary source.
- **Dimensional point:** if `R_macro` and O are dimensionless, Luck has time units; `Luck-E` is not a valid subtraction when E is dimensionless.
- **Outstanding unknowns:** gamma(t), H9, time-grid/update order, O/H9 dependencies, scales, state domain, and mapping from E/I/D to discretionary income and total capital.
- **Boundary:** candidate 4-state forward-Euler closure is not the original model. No full original Jacobian/stability theorem is claimed.
- **Review status:** Issue #5 remains OPEN / UNASSIGNED; no Copilot agent session has been verified active.
- **Required decision:** ACCEPT / REQUEST CHANGES / REJECT / INCONCLUSIVE with separate derivation and source references.

## 2026-12-05 — SHA-02 and cryptography review status after PR #30

- Issue #7 remains OPEN / UNASSIGNED for independent Bitcoin Core v27 source/consensus audit. CI cross-implementation is not third-party independent verification.
- Issue #4 remains OPEN / UNASSIGNED for independent Keccak/SHAKE256/TupleHash review.
- Four Copilot profile definitions remain available, but no running session is confirmed.
- SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — GI UPN source reconciliation and SHA-02 JSONL supplement

- **PR #32:** SHA-02 canonical 192-round JSONL trace, integrity tests, checksum manifest and archive-checking CI merged. See `07_ARCHIVE/SHA02_192_ROUND_TRACE_2026-12-05.jsonl`; 192 records, 61,666 bytes, SHA-256 `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`.
- **PR #33:** UPN source reconciliation merged by repository owner. UPN Sections 4.5–4.6 document M4 (4w5 creativity/whimsy), H9 (9w1 stability/harmonization), and explicit current-step Luck(t)/R_macro(t) recurrence inputs. UPN is a partial report, not a complete raw Branch export.
- **PR #34:** GI audit clarifies H9 semantic-vs-mathematical status. H9's meaning is documented; its formula/scalar mapping, units, domain, dependencies and time law remain missing. gamma(t) remains format-damaged.
- **Review status:** Issue #5 remains OPEN / UNASSIGNED; reviewers should independently verify the same-step I-branch derivation and the H9/M4 distinctions. Issues #4 and #7 remain OPEN / UNASSIGNED.
- **No new agents or sessions:** custom profiles exist, but no Copilot session is verified active.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.

## 2026-12-05 — Ruleset and Auto-merge state

- Ruleset `Elsőtiszt`, ID 28832691, ACTIVE on `~DEFAULT_BRANCH`.
- Latest observed rules: `non_fast_forward`, `deletion`.
- No PR requirement or required CI statuses are active in the Ruleset.
- ChatGPT Codex Connector ID 1144995 remains with `always` bypass.
- Repository Auto-merge capability is enabled, but no automatic merge can be treated as a protected CI gate until the Ruleset requires PRs and exact status checks.


## 2026-12-05 — Issue #5 UPN source refinement

- UPN-REPORT Sections 4.5–4.6 are now recorded in `01_GI_MATHEMATICS/UPN_GI_SOURCE_RECONCILIATION_R1.md`.
- M4 is a documented 4w5 creativity/whimsy analogy; H9 is a documented 9w1 stability/harmonization analogy.
- Neither M4 nor H9 has a calibrated mathematical mapping, formula, scale, unit, domain, dependencies or time law in the recovered record.
- UPN §4.6 explicitly gives same-step `Luck(t)` and `R_macro(t)` inputs. The record is partial and does not replace the complete raw original Branch.
- `gamma(t)` remains format-damaged.
- The conditional I-branch theorem should be reviewed under its explicit non-negative state/coefficient assumptions; the source premise is now explicitly documented, but no independent review result exists.
- Issue #5 remains OPEN / UNASSIGNED; no Copilot session is verified active.


## 2026-12-05 — Issue #5: GI I-branch regression execution

- **PR #36** added `iterate_i_macro_feedback` and three regression tests for the conditional lower bound \(I_t\ge I_0(1+\epsilon_2\beta)^t\).
- **PR #37** recorded successful execution evidence in the GI synthetic test report.
- **CI:** PR #36 Python #47570208590 SUCCESS (41 tests); PR #36 post-merge Python #47570230213 SUCCESS (41 tests); PR #37 Python #47570353975 SUCCESS; PR #37 post-merge Python #47570396789 SUCCESS. SHA-02 and full-header workflows also passed on both PR heads.
- **Review tasks:** independently check the induction, sign/domain assumptions, same-step source premise from UPN §4.6, numerical tolerance and edge cases \(\beta=0\), zero initial I, or negative/sign-changing inputs.
- **Limit:** tests are synthetic and do not prove empirical sign constraints, full-system stability or independent verification.
- **Issue #5:** remains OPEN / UNASSIGNED; no Copilot session is confirmed active.


## 2026-12-05 — Issue #5: exact I recurrence solution and boundary tests

- PR #42 merged the exact finite-sum solution and induction proof for the I recurrence.
- With \(q=1+\epsilon_2\beta\), \(g_t=\alpha E_t+\delta D_t\), the exact solution is \(I_t=q^tI_0+\epsilon_2\sum_{k=0}^{t-1}q^{t-1-k}g_k\).
- Sufficient lower-bound assumptions: E/D non-negative, alpha/delta non-negative, beta and epsilon2 positive, I0 positive; I positivity follows by induction and is not an independent assumption.
- Regression tests compare the closed form to iterative output and check beta=0 constant-I and beta<0 contraction boundaries under zero external forcing.
- CI: PR Python #47571097659 SUCCESS (44 tests); SHA-02 #47571097698 5/5 SUCCESS; full-header #47571097743 SUCCESS; post-merge Python #47571182193 SUCCESS (44 tests).
- **Review status:** OPEN / UNASSIGNED. Independently check the recurrence algebra, assumption sufficiency, boundary interpretation and floating-point tests. No active Copilot session is verified.


## ISR01 — SHA-256 round-inversion mathematics

- **Target:** `02_CRYPTOGRAPHY/SHA256d/ROUND_INVERSION_PROOF.md`
- **Claim scope:** CL-004 single round for fixed W/K and CL-005 fixed schedule composition.
- **Explicit exclusion:** CL-007 complete compression bijectivity in the initial chaining state. The supplied proof does not establish this property.
- **Required review:** independently rederive the inverse algebra; check both identities; assess modular arithmetic and dependencies; state whether any hidden assumptions remain.
- **Acceptance evidence:** reviewer identity, independent derivation, exact tested commit, commands/results and a separate review note or PR.
- **Status:** OPEN / UNASSIGNED. Local tests and GitHub CI are not independent mathematical review.


## CL-007 — multi-round compression structure and elimination cascade

- Issue: https://github.com/NagyLP/ARAKR-RESEARCH/issues/7
- Structural record: 02_CRYPTOGRAPHY/SHA256d/CL007_MULTIRC_STRUCTURAL_THEOREMS_R1.md
- Explicit elimination record: 02_CRYPTOGRAPHY/SHA256d/CL007_MULTIRC_ELIMINATION_CASCADE_R1.md
- Implementation: 04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py and cl007_elimination.py
- Validation: 05_VALIDATION/test_cl007_multirc_probe.py and test_cl007_elimination_verification.py
- Preliminary note supplied for review: 08_AGENTS/REVIEWS/CL007_MULTIRC_PRELIMINARY_REVIEW_R1.md

Required independent tasks:

1. Re-derive T1 shift-linear index count and T2 elimination identities for r=1,2,3.
2. Independently verify that each arbitrary target/free-word reconstruction satisfies the eliminated 8-r output coordinates, and that G_r=0 iff all eight output words match.
3. Re-derive T3 as an additive subgroup of (Z/(2^32 Z))^8, not an F2 vector subspace; verify the alternating-sign parameterization and cardinality.
4. Verify the fixed-point theorem T4 without inferring compression injectivity.
5. Verify the two r=4 coefficient-2 identities and state precisely why multiplication by two is non-invertible; the obstruction is specific to the stated elimination method.
6. Reproduce the r=1 and r=2 free-start counterexamples independently.
7. Do not infer an r=3 collision from successful reconstruction tests. A collision requires two distinct zero-residual free tuples for the same target C.
8. Keep CL-031 (r>=3 non-injectivity) OPEN and CL-007 (64-round compression injectivity) OPEN_NOT_PROVEN unless an actual proof or counterexample is independently established.

Review status: OPEN / UNASSIGNED. The supplied preliminary note is explicitly NOT INDEPENDENTLY CERTIFIED and is not an acceptance review.

