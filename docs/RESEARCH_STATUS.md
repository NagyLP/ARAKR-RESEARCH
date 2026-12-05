# ARAKR Research Status

**Governance baseline:** MASTER-R1, 2026-12-04  
**Audit snapshot:** 2026-12-05 (Europe/Budapest)  
**Repository:** [NagyLP/ARAKR-RESEARCH](https://github.com/NagyLP/ARAKR-RESEARCH) — PUBLIC by Kapitány instruction  
**Default branch:** `master`  
**Master HEAD:** `d963f7b03c983bbc61f5bc52efcab2dac029657c` (PR #37 merge; verified 2026-12-05)

## Merged work

- [PR #1 — bootstrap and governance](https://github.com/NagyLP/ARAKR-RESEARCH/pull/1): MERGED.
- [PR #2 — GI stability audit](https://github.com/NagyLP/ARAKR-RESEARCH/pull/2): MERGED.
- [PR #3 — SHAKE256 / TupleHash256 research](https://github.com/NagyLP/ARAKR-RESEARCH/pull/3): MERGED.
- [PR #6 — status synchronization](https://github.com/NagyLP/ARAKR-RESEARCH/pull/6): MERGED.
- [PR #8 — SHA-02 Python Genesis reference](https://github.com/NagyLP/ARAKR-RESEARCH/pull/8): MERGED.
- [PR #9 — SHA-02 native C++ harness, source audit and Copilot profile definitions](https://github.com/NagyLP/ARAKR-RESEARCH/pull/9): MERGED.
- [PR #10 — post-PR9 status synchronization](https://github.com/NagyLP/ARAKR-RESEARCH/pull/10): MERGED.
- [PR #11 — full CBlockHeader integration harness and test design](https://github.com/NagyLP/ARAKR-RESEARCH/pull/11): MERGED.
- [PR #12 — enable full-header integration in the active SHA-02 workflow](https://github.com/NagyLP/ARAKR-RESEARCH/pull/12): MERGED.

## Workstream status

| Priority | Workstream | Current status |
|---|---|---|
| P0 | Repository infrastructure | Public repository, GitHub API read/write, branch/PR workflow and reproducible Python CI established. |
| P1 | GI original model | MASTER-R1 E/I/D recurrences transcribed. gamma(t), H9, time indexing, units, and full state closure remain open. |
| P1 | GI stability | Preliminary dimensional and conditional analysis documented. Full-system Jacobian and stability NOT established. Five synthetic tests passed locally and in CI. |
| P2 | SHA-02 Bitcoin Core v27.0 | Exact source commit audited. Native Core CSHA256 and the full CBlockHeader::GetHash()/Serialize()/HashWriter path both executed successfully in Actions against the Genesis header. |
| P2 | SHA-02 C1/C2/C3 | C1 from Python compression reference; C2/C3 and displayed hash reproduced by native Core CSHA256. All MASTER-R1 constants match. |
| P2 | SHA-02 history | Deterministic 192-round trace committed and compressed archive present; Issue #13 closed as completed. This is a new trace, not recovery of historical SHA-02-R8. Independent review Issue #7 remains OPEN / UNASSIGNED. |
| P2 | GI-SHA-1024 | SHAKE256 / TupleHash256 reference code and NIST sample test archived. Ten crypto tests passed; 1024-bit output length is not 512-bit collision security. |
| P3 | AI model parameters | Research requirements documented; canonical tensor/metadata serialization not implemented. |
| P4 | GI Wide-Pipe | 2048-bit-state / 1024-bit-output target remains a hypothesis; no full construction or security proof. |
| P4 | GI UltraPipe | Long-term concept only; not specified. |
| P5 | Benchmarks | No CPU benchmark has been run. |

## SHA-02 execution evidence

GitHub Actions run [#47559633992](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559633992) completed successfully:
- exact Bitcoin Core source commit checked: `d82283950f5ff3b2116e705f931c6e89e5fdd0be`;
- `src/crypto/sha256.cpp` compiled and executed in portable standard mode;
- C2, C3, displayed Genesis hash, and chunked `Write()` matched;
- native harness output: `RESULT=PASS`;
- runner: Linux x86_64, GCC 15.2.0;
- Python companion job: 7/7 tests passed.

Runs [#47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243) and [#47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249) now execute the actual `CBlockHeader` type, Core `Serialize()`/`VectorWriter`, `CBlockHeader::GetHash()`, `HashWriter`, and `CSHA256` from the exact pinned source. The serialized header matches the 80-byte reference exactly and raw C3 / displayed hash match. C1 remains computed by the Python compression reference. The 192-round archive was subsequently added and is committed under `07_ARCHIVE/SHA-02-R1/`; see the 2026-12-05 trace report.

## Other test evidence

- [Crypto Actions run #47558215188](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558215188): 10 tests passed.
- [Integrated master run #47558329217](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558329217): 15 tests passed (10 crypto + 5 GI synthetic).
- [Full-header integration run #47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243): actual header serialization and hash job SUCCESS.
- [Combined SHA-02 run #47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249): three jobs SUCCESS (native primitive, full header, Python reference).
- [Integrated Python suite #47560825167](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825167): 22 tests passed.
- These are EXECUTED_TEST results, not INDEPENDENTLY_VERIFIED results.

## Integrity correction

A GitHub read-back comparison found an incorrect 16th Keccak round constant in an earlier uploaded revision. The correction commit is `d69b94b93f132eb40b96e6cd193c20e190e566ad`. Correct value: `0x8000000000008003`; incorrect earlier value: `0x8000000080008003`. The crypto report preserves the discrepancy and correction history.

## Parallel review and Copilot profiles

- [Issue #4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4): independent cryptography review — OPEN / UNASSIGNED.
- [Issue #5](https://github.com/NagyLP/ARAKR-RESEARCH/issues/5): independent GI mathematical review — OPEN / UNASSIGNED.
- [Issue #7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7): SHA-02 source audit — OPEN / UNASSIGNED.
- Four GitHub Copilot custom-agent profiles are merged into `master` through PR #9. They are profile definitions, not active sessions.
- The API attempt to assign Copilot to Issue #7 did not persist. No agent session is reported active; the profile files are prepared only.
- The Kapitány can select Copilot and the corresponding profile via the issue's Assignees UI, subject to Copilot plan and repository policy.

## Phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent activation: explicit Kapitány authorization required.
- Final architecture acceptance: Kapitány only.

## Next technical priorities

1. Obtain independent review of the committed 192-round trace and its C++ cross-implementation.
2. Activate specialist Copilot profiles through issue assignment if explicitly authorized by the Kapitány.
3. Obtain independent reviews for SHA-02, GI and SHAKE/TupleHash.
4. Recover gamma(t) and H9 from the authoritative historical GI source.
5. Close GI dimensional and state/time definitions, then derive the coupled GI Jacobian.
6. Freeze canonical GI-state serialization before digest-schema implementation.


## Latest merge/status snapshot

- PR #10 merged at `e0c0e3e2762559223c242e4d676d239f86309b8f`.
- PR #11 merged at `c457c79b2d0a4bf0e807bc6a24b400c4a50a9ed5`.
- PR #12 merged at `265604a3b9a8ca1550179ef069c9339001db9dd2`; its full-header CI job and companion SHA-02 checks passed.


## 2026-12-05 21:07 CET — Fresh repository audit after Kapitány pull

- **Observed master HEAD:** `6334cfdd5896f100ecceb0a2a45b9afd0b5005fd`.
- **Latest merge commit observed:** PR #19, `Research/sha02 cpp round trace fix r1`.
- **PR #1 bootstrap:** already MERGED; no second merge is required.
- **Earlier bootstrap branch:** `research/bootstrap-r1` is an ancestor of current master (0 commits ahead, 76 behind at audit); it must not be merged again.
- **SHA-02 192-round archive:** present in `07_ARCHIVE/SHA-02-R1/SHA02_GENESIS_192_ROUND_TRACE.csv.gz.base64`; source generator and 7-test suite are present.
- **SHA-02 C++ trace:** corrected Genesis header byte sequence is committed by PR #19. Local C++20/Python byte-for-byte cross-check is reported PASS in the C++ report.
- **C++ GitHub CI limitation:** the observed post-merge run #47563125431 was the Python research suite only. The exact job was subsequently found and its logs inspected: `sha02-192-round-cpp-crosscheck` SUCCESS in run #47564120245. The C++ report now records a successful GitHub Actions cross-check: run #47564120245, job `sha02-192-round-cpp-crosscheck`, including byte-for-byte CSV equality.
- **Current Python CI:** run [#47563125431](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47563125431), run number 146, SUCCESS; its only job was `python-tests`.
- **Issue #13:** CLOSED / COMPLETED after confirming the trace generator, tests, archive and report are present in master.
- **Independent review:** Issues #4, #5 and #7 remain OPEN / UNASSIGNED. Copilot profiles are definitions; no agent session is confirmed active.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.
- **Pull/merge discipline:** the assistant's GitHub connector can manage branches, PRs and merges, but the assistant's local container previously failed native Git network access. Do not claim a native local `git pull` was executed.


## 2026-12-05 — PR #20 merged; follow-on automation branch

- **PR #20:** merged into `master`; merge commit `8183e7b3ab05ba788fce4cd0e7daeb65e8161536`.
- **Merged content:** refreshed project state, research status, and review queue correcting the SHA-02 trace archive status and recording the pending C++ CI uncertainty.
- **Issue #13:** CLOSED / COMPLETED.
- **New follow-on branch:** `research/merge-automation-r3`, based on the observed PR #20 merge commit.
- **Latest observed Actions run:** #47563949726, run number 152, SUCCESS; the observed job was Python research tests.
- **Merge automation:** repository auto-merge and master branch protection are not confirmed configured. A policy document is being added; no unsafe automatic merge is enabled.
- **Copilot specialist profiles:** remain available as definitions; Issues #4, #5 and #7 are still unassigned. No agent session is confirmed active.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — SHA-02 Python/C++ cross-check confirmed in GitHub Actions

- Run [#47564120245](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47564120245): SUCCESS.
- Five SHA-02 jobs succeeded: `python-reference`, `bitcoin-core-cpp`, `cblockheader-integration`, `sha02-192-round-trace`, and `sha02-192-round-cpp-crosscheck`.
- The C++ cross-check job log was inspected. Python and C++ each generated 192 rounds; `cmp` passed; both CSV SHA-256 values were `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`; `CROSS_IMPLEMENTATION=PASS`.
- GitHub Actions artifact ID `15951490426`; actual retention capped at 90 days by repository policy, despite workflow requesting 400.
- Classification: EXECUTED_TEST / CROSS_IMPLEMENTATION_PASS. Not independent third-party verification.


## 2026-12-05 — PR #22 and repeated SHA-02 CI validation

- **Latest observed master HEAD:** `2ea106dd46bc8378abd320a9c87859e4fde878bf`, merge commit for PR #22 (GI stability audit).
- **PR #21:** documentation/automation PR remains open while its updated head is checked; its branch is based on PR #20 and is three commits behind the latest master because PR #22 merged concurrently. Its changed files do not overlap PR #22's changed paths.
- **PR #21 SHA-02 workflow run:** [#47564294529](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47564294529) — all five jobs SUCCESS, including the C++ 192-round cross-check.
- **Python suite:** [#47564294561](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47564294561) — SUCCESS.
- **Full-header integration:** [#47564294535](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47564294535) — SUCCESS.
- C++ and Python trace outputs are byte-identical; checksum equality is recorded in the C++ cross-check report.
- Native auto-merge and master branch protection are still not confirmed configured.


## 2026-12-05 — PR #21 merged: merge automation and SHA-02 CI evidence

- **PR #21:** MERGED — https://github.com/NagyLP/ARAKR-RESEARCH/pull/21
- **Merge commit:** `7fa22b3e5661252217fafc02e446b7eb64e37809`.
- **Merged content:** `00_COMMAND/GITHUB_MERGE_AUTOMATION.md`, updated project state, command log, review queue, research status, and SHA-02 C++ cross-check report.
- **Validation on the PR head:** SHA-02 workflow #47564294529 SUCCESS (all five jobs); Python research suite #47564294561 SUCCESS; full-header integration #47564294535 SUCCESS.
- **C++ cross-check:** job `sha02-192-round-cpp-crosscheck` passed; Python and C++ CSVs compared byte-for-byte, same SHA-256 `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`.
- **Merge method:** merge commit, preserving branch provenance.
- **Automation status:** process documented; repository native auto-merge and `master` branch protection remain unconfirmed, so automatic unattended merge is not yet enabled.
- **Agent status:** specialist Copilot profiles exist, but no sessions are confirmed active; Issues #4, #5 and #7 remain unassigned.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — PR #24 merged: conditional GI coupled-feedback audit

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/24 — MERGED.
- **Merge commit:** `b9f94ae87edf6d5b00e971b42898c0267f121239`.
- **Merged artifact:** `01_GI_MATHEMATICS/GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`.
- **Scope:** candidate discrete Luck-state closure; 4×4 state matrix; conditional spectral-radius greater-than-one result under positive constant feedback assumptions.
- **Limit:** proposed closure only. This does not establish instability of the original GI model; gamma(t), H9, time indexing, units, and parameter ranges remain unresolved.
- **CI:** Python suite #47564839060 SUCCESS, 29 tests; SHA-02 workflow #47564838961 SUCCESS, all five jobs. These are repository execution checks, not independent mathematical verification.
- **Issue #5:** updated with the new derivation and explicit independent-review questions; still OPEN / UNASSIGNED.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — PR #27–#30 merged and Ruleset audit

- **Current master HEAD:** `e103a0dcc7004cc4ec594506b8cb3fa797b71f54` (PR #30 merge).
- **PR #27** — GI state-space and dimensional audit: merged as `96b7361572f1b7572bb1cbd237d51b9da3e1d202`.
- **PR #28** — source reconciliation and conditional original I-branch exponential lower bound: merged as `ef6c11628f2ef583d3a06c94504dd95e1499658c`.
- **PR #29** — unique CI check contexts and Ruleset profile: merged as `c6c9fd58f800ce6713b5cf6c2125728eefe6116d`.
- **PR #30** — Codex Connector bypass identification/remediation note: merged as `e103a0dcc7004cc4ec594506b8cb3fa797b71f54`.

### CI evidence on those PR heads

| PR | Workflow | Result |
|---|---|---|
| #27 | Python #47566922775 | SUCCESS |
| #27 | SHA-02 #47566922760 | 5/5 jobs SUCCESS |
| #27 | Full header #47566922774 | SUCCESS |
| #28 | Python #47567296671 | SUCCESS |
| #28 | SHA-02 #47567296690 | 5/5 jobs SUCCESS |
| #28 | Full header #47567296628 | SUCCESS |
| #29 | Python #47567609145 | SUCCESS |
| #29 | SHA-02 #47567609135 | 5/5 jobs SUCCESS |
| #29 | Full header #47567609352 | SUCCESS |
| #30 | Python #47567804616 | SUCCESS |
| #30 | SHA-02 #47567804722 | 5/5 jobs SUCCESS |
| #30 | Full header #47567804614 | SUCCESS |

Post-merge Python workflows also passed after PR #29 (#47567663824) and PR #30 (#47567880987). These are GitHub Actions execution results, not independent mathematical or cryptographic reviews.

### GI model status

The original MASTER-R1 equations remain unchanged. The new state-space audit documents dimensions, source provenance and minimum closure requirements. The additional I-branch result is conditional on same-step `R_macro(t)`, non-negative E/I/D, `alpha,delta>=0`, `beta>0`, `eps2>0`, and `I0>0`. No original full-system Jacobian or global stability proof has been established. gamma(t) and H9 remain unresolved.

### Ruleset `Elsőtiszt` (ID 28832691)

- Active and targets the default branch.
- The earlier snapshot contained `non_fast_forward`; a subsequent live Ruleset read-back on 2026-12-05 also shows `deletion`.
- No required PR rule, required status-check rule, required conversation-resolution rule, or approval rule is present yet.
- Bypass actor ID `1144995` is ChatGPT Codex Connector with `always` bypass. Removal is recommended; owner action remains pending.
- Exact verified PR check contexts: `python-tests-pull_request`, `python-reference`, `bitcoin-core-cpp`, `sha02-core-cblockheader-integration`, `sha02-192-round-trace`, `sha02-192-round-cpp-crosscheck`, `full-header-cblockheader-integration`.
- Keep `python-tests-push` separate from required PR checks.
- Ruleset still needs owner-side configuration and a test PR to verify enforcement. Repository Auto-merge availability does not prove a safe unattended merge policy.


## 2026-12-05 — PR #32–#34 merged; SHA-02 JSONL and GI source refinements

- **Current master HEAD:** `7f3ff0d2e7ed9c3d91c3875cc0ed8153b560b969`.
- **PR #32** — canonical SHA-02 192-round JSONL trace, tests, checksum manifest and archive integrity CI: merged as `7b3677a5314dafb5259a7adc2746647b12f333b7`.
- **PR #33** — UPN source reconciliation for M4/H9 semantics and same-step recurrence notation: merged by repository owner as `0ac63e6d0dbdf3377cceb318b2806ee72e9cbded`.
- **PR #34** — H9 operational-state clarification in the GI state-space audit: merged as `7f3ff0d2e7ed9c3d91c3875cc0ed8153b560b969`.

### CI evidence

| PR | Workflow | Result |
|---|---|---|
| #32 | Python #47569035748 | SUCCESS |
| #32 | SHA-02 #47569035648 | 5/5 jobs SUCCESS |
| #32 | Full header #47569035647 | SUCCESS |
| #32 | Post-merge Python #47569131639 | SUCCESS |
| #33 | Python #47569407165 | SUCCESS |
| #33 | SHA-02 #47569407324 | 5/5 jobs SUCCESS |
| #33 | Full header #47569407174 | SUCCESS |
| #33 | Post-merge Python #47569420253 | SUCCESS |
| #34 | Python #47569437338 | SUCCESS |
| #34 | SHA-02 #47569437303 | 5/5 jobs SUCCESS |
| #34 | Full header #47569437293 | SUCCESS |
| #34 | Post-merge Python #47569509712 | SUCCESS |

All are GitHub Actions execution results, not independent mathematical or cryptographic reviews.

### SHA-02 JSONL round trace

- Canonical JSONL: `07_ARCHIVE/SHA02_192_ROUND_TRACE_2026-12-05.jsonl`.
- 192 round records; 61,666 bytes.
- SHA-256: `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`.
- Three compression blocks: first SHA-256 block 0; first SHA-256 block 1; second SHA-256 block 0.
- Tests verify block-start states (IV, C1, IV), round continuity, C1/C2/C3 and displayed hash, padding, archive equality and CLI regeneration.
- Workflow now checks the committed CSV gzip archive against the freshly generated file and verifies byte-for-byte JSONL regeneration.
- This is new author-generated trace instrumentation, not historical log recovery or third-party verification.

### GI UPN source reconciliation

- UPN-REPORT Sections 4.5–4.6 now recorded in `01_GI_MATHEMATICS/UPN_GI_SOURCE_RECONCILIATION_R1.md`.
- M4 is described as a 4w5 creativity/whimsy analogy; H9 as a 9w1 stability/harmonization analogy.
- Neither analogy supplies a calibrated numerical mapping, units, domain, dependencies or time law.
- `gamma(t)` remains format-damaged and is not reconstructed.
- UPN Section 4.6 explicitly records same-step `Luck(t)` and `R_macro(t)` inputs. The source report remains partial and is not the complete raw Branch export.
- H9 therefore has a known semantic role but remains mathematically unoperationalized.
- The conditional I-branch lower bound still does not establish a full-system Jacobian or global stability theorem.

### Outstanding independent review

- Issue #5 remains OPEN / UNASSIGNED; it now includes the H9/M4 source distinction and the same-step recurrence proof request.
- Issues #4 and #7 remain OPEN / UNASSIGNED.
- No Copilot agent session is verified active.
- SHA-03 and ARAKR training remain LOCKED.

### Ruleset status

- `Elsőtiszt` Ruleset ID 28832691 remains ACTIVE and targets the default branch.
- Rules: `non_fast_forward` and `deletion` only.
- PR-required, required-status-check, conversation-resolution and approval rules remain absent.
- ChatGPT Codex Connector ID 1144995 retains `always` bypass; removal is recommended.
- Repository Auto-merge capability is enabled, but per-PR Auto-merge requires an explicit per-PR action and only operates when outstanding merge conditions exist. A clean PR cannot be queued retroactively; PR #32's Auto-merge attempt returned `Pull request is in clean status`, then it was merged explicitly.


## 2026-12-05 — PR #32–#34 validation and master state

- **Current master HEAD:** `7f3ff0d2e7ed9c3d91c3875cc0ed8153b560b969`.
- PR #32 merged canonical JSONL round trace; PR #33 merged UPN source reconciliation (owner merge); PR #34 clarified H9 state-space semantics.
- Python/SHA-02/full-header CI all passed on the three PR heads:
  - PR #32: #47569035748; #47569035648 (5/5); #47569035647.
  - PR #33: #47569407165; #47569407324 (5/5); #47569407174.
  - PR #34: #47569437338; #47569437303 (5/5); #47569437293.
- Post-merge Python checks passed: #47569131639, #47569420253, #47569509712.
- SHA-02 JSONL archive: 192 records, 61,666 bytes, SHA-256 `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`. This is newly generated author instrumentation, not historical log recovery or external audit.

### GI source and review boundary

- UPN Section 4.5: M4 = 4w5 creativity/whimsy analogy; H9 = 9w1 stability/harmonization analogy. Neither is numerically operationalized.
- Full gamma(t) remains format-damaged.
- UPN Section 4.6 explicitly gives same-step Luck(t) and R_macro(t) recurrence inputs; the UPN report is a partial reconstruction, not complete raw Branch export.
- H9's scalar/function mapping, units, domain, dependencies and time law remain open.
- Issue #5 remains OPEN / UNASSIGNED. The conditional I-branch bound is not a full-system Jacobian/stability theorem.

### Ruleset and Auto-merge boundary

- Ruleset `Elsőtiszt` remains ACTIVE on the default branch.
- Live rules: `non_fast_forward` and `deletion`; no PR or required-status-check rules.
- ChatGPT Codex Connector ID 1144995 still has `always` bypass.
- Repository Auto-merge feature is enabled, but per-PR Auto-merge is not automatic. PR #32's post-checks attempt returned `Pull request is in clean status`; explicit merge followed.
- Do not treat Auto-merge capability as a substitute for protected-branch conditions.


## 2026-12-05 — GI I-branch feedback regression tests (PR #36–#37)

- **Current master HEAD:** \`d963f7b03c983bbc61f5bc52efcab2dac029657c\`.
- **PR #36:** merged the same-step I-feedback recurrence probe and three tests for the conditional exponential lower bound; merge commit \`f2e4918a9d59a8e2ac443bc4961064fd4f8ec23b\`.
- **PR #37:** updated the synthetic report to EXECUTED and recorded CI logs; merge commit \`d963f7b03c983bbc61f5bc52efcab2dac029657c\`.

### CI execution evidence

| PR | Workflow | Result |
|---|---|---|
| #36 | Python #47570208590 | SUCCESS — 41 tests |
| #36 | SHA-02 #47570208605 | 5/5 jobs SUCCESS |
| #36 | Full header #47570208617 | SUCCESS |
| #36 | Post-merge Python #47570230213 | SUCCESS — 41 tests |
| #37 | Python #47570353975 | SUCCESS |
| #37 | SHA-02 #47570353933 | 5/5 jobs SUCCESS |
| #37 | Full header #47570353950 | SUCCESS |
| #37 | Post-merge Python #47570396789 | SUCCESS |

### Test interpretation

The additional three tests exercise:
1. the \(I_t\ge I_0(1+\epsilon_2\beta)^t\) lower bound under selected non-negative current-step E/D inputs and the stated sign constraints;
2. equality when the E and D contributions are zero;
3. input-shape validation.

The tests are numerical regression checks for the conditional result; they do not prove that the real model's state/parameter values always belong to the tested domain, do not operationalize H9 or \(\gamma(t)\), and do not establish full-system stability or independent review.

### Outstanding GI review

- Issue #5 remains OPEN / UNASSIGNED.
- Request independent verification of the same-step source premise (UPN §4.6), the inequality assumptions, floating-point implementation/tolerance, and boundary cases such as \(\beta=0\) or sign-changing states.
- H9 remains mathematically unoperationalized despite its 9w1 semantic analogy; \(\gamma(t)\) remains format-damaged.


## 2026-12-05 — PR #35–#37 merged; I-branch feedback tests executed

- **Current master HEAD:** `d963f7b03c983bbc61f5bc52efcab2dac029657c` (PR #37 merge).
- **PR #35:** synchronized the repository state after PR #34; merge commit `ff62f458d18d1b32df1b3f7cc12fbb0da8efb0a1`.
- **PR #36:** added `iterate_i_macro_feedback` and three tests for the conditional same-step I-branch feedback lower bound; merge commit `f2e4918a9d59a8e2ac443bc4961064fd4f8ec23b`.
- **PR #37:** recorded the completed execution evidence for PR #36; merge commit `d963f7b03c983bbc61f5bc52efcab2dac029657c`.

### CI evidence

| PR | Workflow | Result |
|---|---|---|
| #36 | Python PR run #47570208590 | SUCCESS; 41 tests |
| #36 | SHA-02 run #47570208605 | 5/5 jobs SUCCESS |
| #36 | Full CBlockHeader run #47570208617 | SUCCESS |
| #36 | Post-merge Python run #47570230213 | SUCCESS; 41 tests |
| #37 | Python PR run #47570353975 | SUCCESS |
| #37 | SHA-02 run #47570353933 | 5/5 jobs SUCCESS |
| #37 | Full CBlockHeader run #47570353950 | SUCCESS |
| #37 | Post-merge Python push runs #47570396789 and #47570447624 | Both SUCCESS |

These are GitHub Actions execution results, not independent mathematical or cryptographic reviews.

### GI conditional I-branch result

- Experiment `ARAKR-GI-DYN-002` is classified `EXECUTED_TEST / CI_PASS`.
- Under the documented recurrence `R_macro(t)=alpha E_t + beta I_t + delta D_t`, with non-negative E/I/D, `alpha,delta>=0`, `beta>0`, `eps2>0`, and `I0>0`, the tests exercise the conditional lower bound `I_t >= I_0(1+eps2*beta)^t`.
- The tests do not establish that the real model always lies in that parameter/state domain, do not operationalize H9 or `gamma(t)`, and do not prove full-system stability.
- UPN Sections 4.5–4.6 remain a partial source record, not the complete raw original Branch.

### Outstanding independent review

- Issue #4: Keccak-f[1600], SHAKE256 and TupleHash256 — OPEN / UNASSIGNED.
- Issue #5: GI recurrence, dimensions and conditional stability — OPEN / UNASSIGNED.
- Issue #7: Bitcoin Core v27 SHA-02 and proof-of-work path — OPEN / UNASSIGNED.
- No independent reviewer decision is recorded. Specialist Copilot profiles exist, but no running Copilot session is verified.
- SHA-03 and ARAKR training remain LOCKED.

### Ruleset and Auto-merge

- Ruleset `Elsőtiszt`, ID 28832691, is ACTIVE on master.
- Live rules: `non_fast_forward` and `deletion` only; no PR requirement or required CI statuses.
- Integration ID 1144995 (ChatGPT Codex Connector) retains `always` bypass; `current_user_can_bypass=never`.
- Repository `allow_auto_merge=true` only means the feature is available. It does not enable Auto-merge on each PR and does not provide missing branch rules.
- Read-only Ruleset inspection is available through the connected GitHub integration; no Ruleset configuration/write action is exposed. Branch-protection read returned 403 under current integration permissions.
- The current Ruleset is therefore not a safe unattended merge gate. PR #37 was merged explicitly after all three PR workflows succeeded.
