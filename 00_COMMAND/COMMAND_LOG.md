# ARAKR Command Log

This log records material project actions. It must distinguish requested, attempted, completed, and independently verified actions.

## 2026-12-05 — MASTER-R1 repository handover

- **Instruction:** Kapitány directed the assistant to continue ARAKR development and authorized GitHub read/write access.
- **Repository observed:** `NagyLP/ARAKR-RESEARCH`.
- **Visibility:** PUBLIC, confirmed by repository listing; the Kapitány explicitly retained public visibility for multi-agent discoverability.
- **Existing history:** five commits observed. Existing history was preserved.
- **Existing documents read:** README, research status, experiment template, original GI baseline, SHA-02 Genesis baseline.
- **Working branch:** `research/bootstrap-r1` created from `master`.
- **SHA-03:** remains LOCKED.
- **ARAKR training:** remains LOCKED.
- **Agent creation:** not performed; roles remain plans.
- **Native SHA-02 tests:** not performed in this action.
- **Independent verification:** not performed in this action.

## Logging rules

For each later action record:

1. Date/time with timezone.
2. Kapitány instruction or applicable authorization.
3. Repository, branch, and pre-action commit.
4. Exact files changed.
5. Tool operation and returned commit SHA.
6. Post-write read-back result.
7. Test commands, exit codes, and archived outputs, where applicable.
8. Independent verification identity and evidence, if applicable.
9. Any unresolved discrepancy or rollback.

Never fill missing results with assumptions. If a call fails, record FAILED or BLOCKED and preserve the error context without credentials.


## 2026-12-05 — Bootstrap branch documentation write and read-back

- **Branch:** `research/bootstrap-r1`.
- **Write operation:** completed using the connected GitHub integration.
- **Files added:**
  - `00_COMMAND/PROJECT_STATE.md` — commit `0fd06c26ef0a43f83d34d20d08ac6ed4925d3e30`
  - `00_COMMAND/PHASE_LOCKS.md` — commit `be23e8314d3f3280e268a6098951788952a06606`
  - `01_GI_MATHEMATICS/README.md` — commit `48541e7bb826cd5def850354b4bc3ffc309149b2`
  - `02_CRYPTOGRAPHY/README.md` — commit `2687e5820cc8b3b36e0cd90744fb3a47c11e943f`
  - `03_AI_PARAMETERS/README.md` — commit `ca26ee22a47b5f2f7fac613e0d222ba86181b38c`
  - `04_IMPLEMENTATIONS/README.md` — commit `8c62768e39a879fef4fd06e2275152c1af8fd22c`
  - `05_VALIDATION/README.md` — commit `d1b80dad54cc72f062ad22d9cc2cdaa47c55ca41`
  - `06_BENCHMARKS/README.md` — commit `3c48a7ca61e52955ba420e5be6e9255a38bdd492`
  - `07_ARCHIVE/README.md` — commit `c14401250f1998bd2b37d14187c6f4f4d50c875d`
  - `08_AGENTS/Agent_Roles.md` — commit `7e9969a4a9de2153fa11e9e24251057eecf37275`
  - `09_RESEARCH_PROPOSALS/README.md` — commit `4c6fce135f2cc158afa5a840fb256920ab0886a1`
- **Files updated:**
  - `research/GI/ORIGINAL_MODEL.md` — commit `bbd2c0ed7072da2794ad71f4e68ea272ce599005`; added the three E/I/D recurrences as supplied by MASTER-R1 and preserved unresolved gamma(t)/H9 definitions.
  - `docs/RESEARCH_STATUS.md` — commit `ed36ecc52ec9862e135dcfb9632f944c88b50423`.
- **Read-back:** all 14 added/updated paths were fetched successfully from `research/bootstrap-r1`; blob identifiers and non-empty content were returned.
- **Branch check:** GitHub branch search returned `research/bootstrap-r1`.
- **master:** not modified by these bootstrap writes.
- **Tests:** no SHA-02, SHAKE256, TupleHash, GI numerical, C++ or benchmark test was run as part of this bootstrap.
- **Verification level:** GitHub write/read-back confirmed for the listed files; this is not an independent repository audit.


## 2026-12-05 — Draft review opened

- **Pull request:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/1
- **PR number:** 1
- **Source branch:** `research/bootstrap-r1`
- **Target branch:** `master`
- **State:** OPEN / DRAFT / NOT MERGED.
- **Head commit at PR creation:** `8a068cf69cd6e6e3083afa758ca887bc5b15556e`
- **Purpose:** Kapitány review of governance/index bootstrap and GI transcription correction.
- **No direct write to master and no merge operation was performed.**


## 2026-12-05 — PR #1 merge confirmed

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/1
- **State:** CLOSED / MERGED.
- **Merge commit:** `e2fb0ee567d07c4bfd6436922bd96b75d0f8201b`.
- The earlier OPEN / DRAFT entry above records the state when the PR was created; this later entry records the subsequent merge.

## 2026-12-05 — GI and cryptography research streams merged

### PR #2 — GI stability audit

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/2
- **State:** CLOSED / MERGED.
- **Merge commit:** `10a774d28fd87f4dde929a56b9ed0d1cac22af72`.
- **Merged scope:** preliminary GI dimensional/conditional-stability audit, synthetic recurrence probe, and test report.
- **Evidence status:** theoretical conditional derivations plus five synthetic execution tests; not a full GI stability proof.

### PR #3 — SHAKE256 / TupleHash256

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/3
- **State:** CLOSED / MERGED.
- **Merge commit:** `ebebdcff01482f3707410f04fdd2070b3fb86692`.
- **Merged scope:** Python Keccak/SHAKE256/TupleHash256 reference, NIST sample test, design note, test report, and Python GitHub Actions workflow.

## 2026-12-05 — Keccak round-constant discrepancy and correction

- **Finding:** strict comparison of the GitHub-read-back file with the locally tested working copy showed a mismatch at the 16th Keccak-f[1600] round constant.
- **Incorrect earlier uploaded value:** `0x8000000080008003`.
- **Correct value:** `0x8000000000008003`.
- **Failure reproduction:** the earlier GitHub version failed SHAKE256 known-answer, SHAKE256/hashlib, and NIST TupleHash sample #4 checks when materialized locally.
- **Correction commit:** `d69b94b93f132eb40b96e6cd193c20e190e566ad`.
- **Corrected source Git blob:** `5a10de99bdb34583fc826dc22f6516d0d95a39d2`.
- **Test-file Git blob:** `04157125858efc81cb22d6dc04169eeed5e2e25c`.
- The corrected source and test files were fetched back from GitHub and locally materialized byte-for-byte before the passing test execution.
- The previous pre-correction report wording was inaccurate about the uploaded revision; the corrected report now preserves the defect and correction history.

## 2026-12-05 — Verified test executions

- **Crypto Actions run:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558215188
  - Commit: `d69b94b93f132eb40b96e6cd193c20e190e566ad`
  - Result: SUCCESS; 10 tests passed on Python 3.13.18 / Ubuntu 26.04.
- **Integrated master Actions run:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558329217
  - Commit: `ebebdcff01482f3707410f04fdd2070b3fb86692`
  - Result: SUCCESS; 15 tests passed (10 crypto + 5 GI synthetic).
- **Local integrated run:** 15 tests passed after all four implementation/test files were fetched from GitHub and their local Git blob identifiers matched the GitHub-returned blob identifiers.
- **Classification:** EXECUTED_TEST. These results are not independent third-party verification.

## 2026-12-05 — Independent review requests opened

- **Issue #4:** https://github.com/NagyLP/ARAKR-RESEARCH/issues/4 — independent Keccak/SHAKE256/TupleHash256 review; OPEN / UNASSIGNED.
- **Issue #5:** https://github.com/NagyLP/ARAKR-RESEARCH/issues/5 — independent GI mathematical review; OPEN / UNASSIGNED.
- These are public review work packets. No external reviewer has been assigned or confirmed active.
- No additional AI agent is represented as created or running. The connected toolset does not expose a sub-agent spawn operation.

## 2026-12-05 — Current status synchronization

- **Snapshot master HEAD:** `ebebdcff01482f3707410f04fdd2070b3fb86692`.
- **Sync branch:** `research/status-sync-r1`, created from master.
- **Files refreshed on the sync branch:** `00_COMMAND/PROJECT_STATE.md`, `docs/RESEARCH_STATUS.md`, and both test reports.
- **Additional file:** `08_AGENTS/REVIEW_QUEUE.md` records unassigned independent review work packets.
- **master:** not modified by this status synchronization.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.

## 2026-12-05 — Native Git network limitation

- A direct `git ls-remote https://github.com/NagyLP/ARAKR-RESEARCH.git` attempt from the assistant's local execution container failed with DNS resolution failure.
- GitHub MCP/API file reads, branch operations, pull requests, and GitHub Actions checkout succeeded.
- Do not claim that a native `git pull` was completed in the assistant's local container.


## 2026-12-05 — PR #8 SHA-02 Python reference merged

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/8
- **State:** CLOSED / MERGED.
- **Merge commit:** `43377657ca40c621421c562f82166197dc583851`.
- **Merged paths:** `04_IMPLEMENTATIONS/Python/sha02_genesis_reference.py`, `05_VALIDATION/test_sha02_genesis_reference.py`.
- **Python test count:** 7, all passed in GitHub Actions on the SHA-02 branch.
- **Scope limitation:** PR #8 did not include the C++ harness or source-audit report; those remained in a later development stream.

## 2026-12-05 — SHA-02 native Bitcoin Core v27.0 execution

- **Pinned upstream:** `bitcoin/bitcoin`, commit `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.
- **GitHub Actions run:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559633992
- **Result:** SUCCESS.
- **Jobs:** `bitcoin-core-cpp` SUCCESS; `python-reference` SUCCESS.
- **Source pin:** workflow checked the exact `git rev-parse HEAD` against the requested 40-character commit.
- **Runner:** Linux x86_64, kernel `7.0.0-1020-azure`.
- **Compiler:** GCC 15.2.0 (`g++ (Ubuntu 15.2.0-16ubuntu1)`).
- **Python:** 3.14.4.
- **Build:** Core `src/crypto/sha256.cpp` compiled with the ARAKR C++ harness, `-std=c++20 -O2 -DDISABLE_OPTIMIZED_SHA256`.
- **Runtime:** Core `SHA256AutoDetect()` selected `standard`; 80-byte header; C2, C3 and displayed Genesis hash matched; chunked and one-shot C2 matched; `RESULT=PASS`.
- **Python companion:** 7/7 SHA-02 reference tests passed.
- **Scope limitation:** harness hashes a manually serialized 80-byte header through Core `CSHA256`; it does not instantiate the full `CBlockHeader::GetHash()` / `HashWriter` serialization stack. C1 is still from the Python SHA-256 compression reference. The 192-round archive remains absent.
- **Classification:** EXECUTED_TEST, not INDEPENDENTLY_VERIFIED.

## 2026-12-05 — SHA-02 source and native execution records

- Added `02_CRYPTOGRAPHY/SHA256d/SHA02_SOURCE_AUDIT_BTC_V27.md`, pinned source links and line anchors.
- Added `04_IMPLEMENTATIONS/Cpp/sha02_genesis.cpp`.
- Added `05_VALIDATION/SHA02_NATIVE_CPP_EXECUTION_REPORT_2026-12-05.md`.
- Added `05_VALIDATION/SHA02_PYTHON_REFERENCE_REPORT_2026-12-05.md`.
- Added `.github/workflows/sha02-bitcoin-core-reference.yml`, including source commit verification, toolchain logging, compile, and run steps.
- SHA-02 reference constants C1/C2/C3/display hash were not modified.

## 2026-12-05 — Copilot specialist profiles prepared

- Added four custom profile definitions under `.github/agents/`:
  - `sha02-source-auditor.agent.md`
  - `crypto-independent-verifier.agent.md`
  - `gi-dynamics-mathematician.agent.md`
  - `research-archive-auditor.agent.md`
- Added `08_AGENTS/COPILOT_AGENT_PROFILES.md`.
- Updated `08_AGENTS/Agent_Roles.md` and `08_AGENTS/REVIEW_QUEUE.md`.
- Attempted to assign Copilot to Issue #7 using the GitHub API; the write did not persist. Issue read-back showed `assignees: null`.
- No Copilot agent session or external reviewer is claimed active.
- GitHub Copilot activation path: after profile files are merged into `master`, assign Copilot through the issue's Assignees UI and select the intended custom profile, subject to plan and repository policies.

## 2026-12-05 — Clean SHA-02 review branch

- **Branch:** `research/sha02-native-cpp-r1`.
- **Base:** current `master` at `43377657ca40c621421c562f82166197dc583851`.
- **Purpose:** avoid the prior development branch's one-commit divergence after PR #8 was merged.
- **Changes:** SHA-02 audit, C++ harness, workflow, native/Python execution reports, four Copilot profile definitions, profile index, project status, review queue, and command log.
- **Master:** not modified by this work.
- **Branch comparison before final documentation sync:** 10 commits ahead, 0 behind. Re-check the final comparison after the command-log update.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — PR #9 SHA-02 native C++ and specialist profiles merged

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/9
- **State:** CLOSED / MERGED.
- **Merge commit:** `21c8e1eede078cef8a4ba66d478b0d26a552ffbf`.
- **Merged paths:** SHA-02 source audit, C++ `CSHA256` harness, Bitcoin Core pinned-source workflow, native/Python execution reports, four `.agent.md` specialist profiles, and profile index.
- **Actions evidence:** run #47559633992 SUCCESS; the native Core C++ and Python jobs both passed.
- **Agent profiles:** files now exist on `master`; this does not mean any Copilot agent has been assigned or started.
- **Assignment attempt:** GitHub API assignment to Issue #7 did not persist; read-back showed no assignee.
- **SHA-03 and ARAKR training:** remain LOCKED.

## 2026-12-05 — Post-merge status synchronization

- **Base:** PR #9 merge commit `21c8e1eede078cef8a4ba66d478b0d26a552ffbf`.
- **Branch:** `research/status-sync-sha02-r1`.
- **Purpose:** update project state, status, command log, agent role mapping, and independent review queue after PR #9 merged.
- **No direct write to master.**


## 2026-12-05 — PR #10 and PR #11 merge confirmation

### PR #10 — post-PR9 status synchronization
- **State:** CLOSED / MERGED.
- **Merge commit:** `e0c0e3e2762559223c242e4d676d239f86309b8f`.
- **Scope:** project status, command log, Copilot profile state, and review queue synchronization.

### PR #11 — full CBlockHeader integration harness and test design
- **State:** CLOSED / MERGED.
- **Merge commit:** `c457c79b2d0a4bf0e807bc6a24b400c4a50a9ed5`.
- **Scope:** `04_IMPLEMENTATIONS/Cpp/sha02_cblockheader_integration.cpp` and `05_VALIDATION/SHA02_CBLOCKHEADER_INTEGRATION_TEST_DESIGN_R1.md`.
- **Important:** PR #11 did not include the workflow extension that launches the integration job; this was added in the later PR #12.

## 2026-12-05 — Full CBlockHeader Genesis integration executed

- **Dedicated job:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243
- **Combined SHA-02 workflow:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249
- **Integrated Python suite:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825167
- **Result:** all relevant jobs SUCCESS; integrated Python suite 22/22 tests passed.
- **Source pin:** Bitcoin Core v27.0 commit `d82283950f5ff3b2116e705f931c6e89e5fdd0be`, checked during each native job.
- **Runner:** Linux x86_64.
- **Compiler:** GCC 15.2.0.
- **Full header job:** compiled `src/crypto/sha256.cpp`, `src/primitives/block.cpp`, and the ARAKR integration harness from the pinned Core source.
- **Execution path:** actual `CBlockHeader` object → Core `VectorWriter` / `Serialize()` → actual `CBlockHeader::GetHash()` → `HashWriter` → `CSHA256`.
- **Observed:** serialized header length 80; bytes matched the exact Genesis header; raw C3 and displayed Genesis hash matched; `RESULT=PASS`.
- **Remaining:** C1 still comes from the Python compression reference; full Bitcoin Core node not built; 192-round archive missing; independent review not completed.
- **Classification:** EXECUTED_TEST, not INDEPENDENTLY_VERIFIED.

## 2026-12-05 — PR #12 workflow extension

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/12
- **State at this log update:** OPEN / DRAFT / NOT MERGED.
- **Branch:** `research/sha02-full-header-ci-r2`.
- **Change:** add the `cblockheader-integration` job to the existing SHA-02 workflow on PR validation.
- **CI:** all three pull-request workflow runs completed successfully (full-header job #47560825243; combined SHA-02 #47560825249; Python suite #47560825167).
- **Master:** remains at PR #11 merge commit for the snapshot; no direct write or merge was performed by the assistant.


## 2026-12-05 — PR #12 workflow extension merged

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/12
- **State:** CLOSED / MERGED.
- **Merge commit:** `265604a3b9a8ca1550179ef069c9339001db9dd2`.
- **Merged path:** `.github/workflows/sha02-bitcoin-core-reference.yml`; adds the full `CBlockHeader` integration job to the existing SHA-02 workflow.
- **Actions validation before merge:**
  - Run #47560825243: full `cblockheader-integration` job SUCCESS.
  - Run #47560825249: `bitcoin-core-cpp`, `cblockheader-integration`, `python-reference` all SUCCESS.
  - Run #47560825167: 22 Python tests passed.
- **Master now contains:** the full test harness, test design, and the active workflow job required to execute it.

## 2026-12-05 — Post-PR12 status synchronization

- **Base master commit:** `265604a3b9a8ca1550179ef069c9339001db9dd2`.
- **Branch:** `research/status-sync-sha02-fullheader-r1`.
- **Purpose:** synchronize project state, status, command log, review queue, and SHA-02 evidence documents after PR #12 merged.
- **No direct write to master.**


## 2026-12-05 — PR #14 merged; 192-round archive and CI evidence in master

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/14
- **State:** CLOSED / MERGED.
- **Merged scope:** post-PR12 status synchronization, SHA-02 full-header evidence, new SHA-02 192-round trace generator/tests/archive, and CI integration.
- **Trace workflow run:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47561777917 — SUCCESS.
- **Integrated Python test suite:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47561777889.
- **Artifact name:** `SHA02-GENESIS-192-ROUND-R1`; retention 400 days.
- **Trace tests:** 7 local tests passed; the CI trace job completed successfully.
- **CSV record:** 192 round rows + header; CSV SHA-256 `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`.
- **Compressed record:** 8,110 bytes; gzip SHA-256 `0684a86e098b7d6ace4f2c070137abd4b8874a3b2972a4c92f0042873b3383cf`.
- **Durable repository copy:** `07_ARCHIVE/SHA-02-R1/SHA02_GENESIS_192_ROUND_TRACE.csv.gz.base64`.
- **Historical boundary:** fresh deterministic 3×64 trace, not recovery of a historical SHA-02-R8 trace and not a Core private-state dump.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.

## 2026-12-05 — CI evidence synchronization branch

- **Branch:** `research/sha02-192-round-ci-evidence-r1`.
- **Base:** current master after PR #14 merge.
- **Purpose:** synchronize project status, archive README, SHA-02 source audit, execution report, and command log with successful 192-round trace CI.
- **No direct write to master.**


## 2026-12-05 — PR #20 merge observed and follow-on work

- **PR #20:** merged into `master`; merge commit `8183e7b3ab05ba788fce4cd0e7daeb65e8161536`.
- **Observed merged changes:** updated `docs/RESEARCH_STATUS.md`, `00_COMMAND/PROJECT_STATE.md`, and `08_AGENTS/REVIEW_QUEUE.md` to reflect the archived SHA-02 192-round trace, Issue #13 completion, and the still-unconfirmed C++ Actions cross-check.
- **Issue #13:** closed as COMPLETED after archive presence was confirmed.
- **Latest observed Actions run:** #47563949726 (run 152) SUCCESS; the job was Python research tests only.
- **Follow-on branch:** `research/merge-automation-r3`, created from the PR #20 merge commit.
- **Purpose:** document safe GitHub native auto-merge and branch protection prerequisites; update the status after the PR #20 merge.
- **No direct write to master.**
- **Native auto-merge:** not enabled; repository branch protection and required status checks cannot be inspected or configured through the connected GitHub actions currently available.
- **Agent activation:** Copilot profiles remain prepared but inactive; no active session is claimed.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — SHA-02 C++ 192-round cross-check passed in PR #21 CI

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/21
- **SHA-02 workflow run:** https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47564120245 — SUCCESS.
- **Jobs:** `python-reference`, `bitcoin-core-cpp`, `cblockheader-integration`, `sha02-192-round-trace`, `sha02-192-round-cpp-crosscheck` all SUCCESS.
- **C++ cross-check job ID:** `145811887433`.
- **Log inspection:** Python and C++ both generated 192 rounds; all four reference digests/hashes matched; `cmp` passed; `CROSS_IMPLEMENTATION=PASS`.
- **CSV SHA-256:** both Python and C++ outputs `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`.
- **Artifact:** ID `15951490426`, 9,224 bytes, artifact ZIP SHA-256 `d1e4469d11909e4b05555c05c3973c615ad73a837a6bb2e5ce4816fd4e70a398`.
- **Retention caveat:** workflow requested 400 days; GitHub capped the artifact at 90 days under repository policy.
- **Classification:** EXECUTED_TEST / CROSS_IMPLEMENTATION_PASS; not third-party independent verification.


## 2026-12-05 — PR #22 merge and repeated PR #21 validation

- **Latest observed master HEAD:** `2ea106dd46bc8378abd320a9c87859e4fde878bf`, merge commit for PR #22 (GI stability audit).
- **PR #21:** still open at the time of this log update; source branch `research/merge-automation-r3`; its base was PR #20 merge `8183e7b3ab05ba788fce4cd0e7daeb65e8161536`.
- **Branch divergence:** master is three commits ahead of PR #21 branch due to PR #22; PR #21 has ten commits beyond the common base. Its changed file paths do not overlap PR #22's two changed files.
- **SHA-02 run #47564294529:** SUCCESS; all five jobs succeeded, including `sha02-192-round-cpp-crosscheck`.
- **Python research suite #47564294561:** SUCCESS.
- **Full-header integration #47564294535:** SUCCESS.
- **C++ cross-check job ID:** `145812431598`; Python and C++ outputs were generated and compared by `cmp`; job concluded SUCCESS.
- **Classification:** EXECUTED_TEST / CROSS_IMPLEMENTATION_PASS; not external third-party audit.


## 2026-12-05 — PR #21 merged

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/21
- **State:** CLOSED / MERGED.
- **Merge method:** merge commit.
- **Merge commit:** `7fa22b3e5661252217fafc02e446b7eb64e37809`.
- **Merged scope:** GitHub native pull/merge automation policy; synchronized project state, review queue, research status; SHA-02 C++ cross-check report updated with confirmed CI result.
- **Validation:** SHA-02 workflow #47564294529 all five jobs SUCCESS; Python research suite #47564294561 SUCCESS; full-header integration #47564294535 SUCCESS.
- **Cross-check evidence:** Python and C++ trace CSVs compared byte-for-byte; both SHA-256 values `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`; C++ job emitted `CROSS_IMPLEMENTATION=PASS`.
- **Governance:** SHA-03 and ARAKR training remain LOCKED. No Copilot agent session is claimed active.


## 2026-12-05 — PR #24 merged: conditional GI coupled-feedback audit

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/24
- **State:** CLOSED / MERGED.
- **Merge commit:** `b9f94ae87edf6d5b00e971b42898c0267f121239`.
- **Files:** `01_GI_MATHEMATICS/GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`, `01_GI_MATHEMATICS/README.md`.
- **Conditional derivation:** candidate discrete Luck-state closure, 4×4 transition matrix, and proof that spectral radius exceeds one under stated positive feedback assumptions.
- **Limit:** this is not a theorem about the original GI system; full original stability remains OPEN.
- **Python CI:** run #47564839060 SUCCESS; 29 tests passed.
- **SHA-02 CI:** run #47564838961 SUCCESS; all five jobs passed.
- **Issue #5:** received the independent review questions and PR #24 merge reference; remains OPEN / UNASSIGNED.
- **No agent session is claimed active.**
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — PR #27: GI state-space and dimensional audit

- **Branch:** `research/gi-state-space-dimension-audit-r1`.
- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/27 — MERGED.
- **Merge commit:** `96b7361572f1b7572bb1cbd237d51b9da3e1d202`.
- **Files:** `01_GI_MATHEMATICS/GI_STATE_SPACE_DIMENSION_AUDIT_R1.md`, `01_GI_MATHEMATICS/README.md`.
- **Scope:** dimensional constraints, time/index ambiguities, candidate Markov closure, missing GI output mapping, explicit candidate-vs-original boundary.
- **CI:** Python #47566922775 SUCCESS; SHA-02 #47566922760 all 5 jobs SUCCESS; CBlockHeader #47566922774 SUCCESS.
- **Read-back:** PR state MERGED; master contained the audit and updated index.

## 2026-12-05 — PR #28: GI source reconciliation and I-branch lower bound

- **Branch:** `research/gi-source-reconciliation-r1`.
- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/28 — MERGED by repository owner (observed).
- **Merge commit:** `ef6c11628f2ef583d3a06c94504dd95e1499658c`.
- **Files:** GI state-space audit and GI README index.
- **Source:** Library reconstruction dated 2026-11-01 gives explicit `Luck(t)` and `R_macro(t)`, but is based on partial UPN material and is not the complete original Branch.
- **Derivation:** conditional exponential lower bound `I_t >= (1+eps2*beta)^t*I_0` for current-step macro input, non-negative E/D, `alpha,delta>=0`, `beta>0`, `eps2>0`, `I_0>0`; I positivity follows by induction.
- **Limit:** not a full-system stability theorem; time-index interpretation requires full raw-source authentication. gamma(t) damaged; H9's mathematical mapping is unspecified (its 9w1 semantic analogy is documented in UPN-REPORT).
- **CI:** Python #47567296671 SUCCESS; SHA-02 #47567296690 5/5 SUCCESS; CBlockHeader #47567296628 SUCCESS.
- **Issue #5:** reviewer request extended; remains OPEN / UNASSIGNED.

## 2026-12-05 — PR #29: Ruleset CI contexts

- **Branch:** `research/github-ruleset-ci-contexts-r1`.
- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/29 — MERGED.
- **Merge commit:** `c6c9fd58f800ce6713b5cf6c2125728eefe6116d`.
- **Files:** three GitHub Actions workflow definitions; `00_COMMAND/GITHUB_RULESET_PROFILE_R1.md`.
- **Change:** Python check name event-specific; SHA-02 and full-header CBlockHeader integration contexts disambiguated.
- **Verified PR contexts:** `python-tests-pull_request`, `python-reference`, `bitcoin-core-cpp`, `sha02-core-cblockheader-integration`, `sha02-192-round-trace`, `sha02-192-round-cpp-crosscheck`, `full-header-cblockheader-integration`.
- **CI:** Python #47567609145 SUCCESS; SHA-02 #47567609135 5/5 SUCCESS; full-header #47567609352 SUCCESS. Post-merge Python #47567663824 SUCCESS.

## 2026-12-05 — PR #30: Codex Connector Ruleset bypass clarification

- **Branch:** `research/ruleset-bypass-clarification-r1`.
- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/30 — MERGED.
- **Merge commit:** `e103a0dcc7004cc4ec594506b8cb3fa797b71f54`.
- **File:** `00_COMMAND/GITHUB_RULESET_PROFILE_R1.md`.
- **Finding:** bypass actor ID `1144995` maps to the ChatGPT Codex Connector GitHub App; Ruleset currently sets `bypass_mode=always`.
- **Recommendation:** remove that bypass; PR-only bypass is still not equivalent to required checks because the actor can bypass protections at merge.
- **CI:** Python #47567804616 SUCCESS; SHA-02 #47567804722 5/5 SUCCESS; full-header #47567804614 SUCCESS. Post-merge Python #47567880987 SUCCESS.
- **Scope boundary:** the PR changed documentation only; it did not alter the Ruleset settings.

## 2026-12-05 — Ruleset observation after owner UI changes

- **Ruleset:** `Elsőtiszt`, ID `28832691`, active, target `~DEFAULT_BRANCH` (master).
- **Ruleset snapshot at this earlier point:** `non_fast_forward` only. This blocked force pushes but did not require PRs, CI checks, reviews or conversation resolution; a later UI/API snapshot on 2026-12-05 also shows `deletion`.
- **Bypass:** Integration ID `1144995` / ChatGPT Codex Connector remains with `always` mode.
- **Outstanding:** owner-side Ruleset settings and bypass removal are not yet confirmed. Do not say the master branch is fully protected.
- **Verified PR status checks:** all seven exact names are recorded in `00_COMMAND/GITHUB_RULESET_PROFILE_R1.md`.


## 2026-12-05 — PR #32: SHA-02 canonical JSONL round trace

- **Branch:** `research/sha02-roundtrace-jsonl-r2`.
- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/32 — MERGED.
- **Merge commit:** `7b3677a5314dafb5259a7adc2746647b12f333b7`.
- **Files:** `04_IMPLEMENTATIONS/Python/sha02_round_trace.py`, `05_VALIDATION/test_sha02_round_trace.py`, supplementary report, canonical 192-row JSONL archive, checksum manifest and SHA-02 workflow update.
- **Archive:** 61,666 bytes; SHA-256 `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`.
- **PR CI:** Python #47569035748 SUCCESS; SHA-02 #47569035648 all five jobs SUCCESS; full-header #47569035647 SUCCESS.
- **Auto-merge attempt:** per-PR Auto-merge was attempted after the PR had reached clean status. GitHub returned `Pull request is in clean status`. The PR was then merged by explicit merge-commit action after checks were inspected.
- **Post-merge Python:** #47569131639 SUCCESS.
- **Classification:** executed CI tests and author-generated trace; not historical trace recovery or independent third-party audit.

## 2026-12-05 — PR #33: UPN GI source reconciliation

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/33 — MERGED by repository owner.
- **Merge commit:** `0ac63e6d0dbdf3377cceb318b2806ee72e9cbded`.
- **Files:** `UPN_GI_SOURCE_RECONCILIATION_R1.md`, updated GI state-space audit and GI README index.
- **Source:** UPN-REPORT Sections 4.5–4.6 (Library record). The source is partial; no complete raw Branch export or full original server-side chronology is claimed.
- **Findings:** M4 is described as 4w5 creativity/whimsy; H9 as 9w1 stability/harmonization; gamma(t) remains format-damaged; recurrence inputs explicitly use current-step Luck(t) and R_macro(t).
- **PR CI:** Python #47569407165 SUCCESS; SHA-02 #47569407324 all five jobs SUCCESS; full-header #47569407174 SUCCESS.
- **Post-merge Python:** #47569420253 SUCCESS.

## 2026-12-05 — PR #34: H9 state-space clarification

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/34 — MERGED.
- **Merge commit:** `7f3ff0d2e7ed9c3d91c3875cc0ed8153b560b969`.
- **File:** `01_GI_MATHEMATICS/GI_STATE_SPACE_DIMENSION_AUDIT_R1.md`.
- **Change:** H9 is represented as a semantically described but mathematically unoperationalized input. Its scalar/function mapping, units, domain, dependencies and time law remain open.
- **PR CI:** Python #47569437338 SUCCESS; SHA-02 #47569437303 all five jobs SUCCESS; full-header #47569437293 SUCCESS.
- **Post-merge Python:** #47569509712 SUCCESS.

## 2026-12-05 — Stale SHA-02 PRs closed as superseded

- **PR #15:** CLOSED / SUPERSEDED, not merged. Its detailed JSONL generator, tests, archive and checksum were transferred to a fresh master-based branch and merged via PR #32.
- **PR #17:** CLOSED / SUPERSEDED, not merged. Its committed CSV gzip archive verification was transferred into the SHA-02 workflow in PR #32.
- **PR #26:** CLOSED / SUPERSEDED, not merged. Its source audit, native harness, CI workflow and specialist profile files were already present in master; no unique unmerged implementation remained.
- Each PR received a comment documenting the superseding path and merge location.

## 2026-12-05 — Current Ruleset / Auto-merge observation

- Ruleset `Elsőtiszt`, ID `28832691`, ACTIVE on `~DEFAULT_BRANCH`.
- Latest observed rules: `non_fast_forward` and `deletion`.
- No PR requirement, required status-check rule, conversation-resolution rule or approval rule is present.
- Bypass actor `1144995` is the ChatGPT Codex Connector and retains `always` mode.
- Repository-level `allow_auto_merge=true` is feature availability only. It does not enable per-PR Auto-merge by itself.
- Per-PR Auto-merge enable was rejected on PR #32 because GitHub already considered it clean; explicit merge was then performed after all seven checks passed.
- A safe automated merge gate still requires the live Ruleset to require PRs and exact status contexts, and requires removal or explicit reconsideration of the unconditional bypass.


## 2026-12-05 — PR #36: conditional I-branch feedback probe

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/36 — MERGED by repository owner.
- **Merge commit:** `f2e4918a9d59a8e2ac443bc4961064fd4f8ec23b`.
- **Branch:** `research/gi-i-feedback-bound-tests-r1`.
- **Files:** `04_IMPLEMENTATIONS/Python/gi_recurrence_probe.py`, `05_VALIDATION/test_gi_recurrence_probe.py`, synthetic GI report.
- **Implementation:** `iterate_i_macro_feedback` uses current-step \(R_{macro}(t)=\alpha E_t+\beta I_t+\delta D_t\).
- **New regression tests:** three — non-negative multi-case lower-bound test, exact equality test for E=D=0, input-length rejection test.
- **PR CI:** Python #47570208590 SUCCESS, log reports 41 tests; SHA-02 #47570208605 5/5 SUCCESS; full-header #47570208617 SUCCESS.
- **Post-merge Python:** #47570230213 SUCCESS, log reports 41 tests.
- **Limit:** numerical regression only. Conditional bound does not establish full GI system stability or verify empirical state/parameter constraints.

## 2026-12-05 — PR #37: record GI regression test execution

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/37 — MERGED.
- **Merge commit:** `d963f7b03c983bbc61f5bc52efcab2dac029657c`.
- **File:** `05_VALIDATION/GI_SYNTHETIC_PROBE_REPORT_2026-12-05.md`.
- **Status changed:** ARAKR-GI-DYN-002 changed from IMPLEMENTED / AWAITING EXECUTION to EXECUTED.
- **PR CI:** Python #47570353975 SUCCESS; SHA-02 #47570353933 5/5 SUCCESS; full-header #47570353950 SUCCESS.
- **Post-merge Python:** #47570396789 SUCCESS.
- **Evidence classification:** EXECUTED_TEST / CI_PASS, not INDEPENDENTLY VERIFIED.



## 2026-12-05 — PR #42: exact I-branch solution and beta-boundary tests

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/42 — MERGED.
- **Branch:** `research/gi-i-branch-closed-form-r1`.
- **Merge commit:** `06d48503296fdae3f3514f3bf3c386c965c8a799`.
- **Files:** GI state-space/dimensional audit, GI README, GI synthetic test report, `test_gi_recurrence_probe.py`.
- **Mathematical result:** for \(q=1+\epsilon_2\beta\), \(g_t=\alpha E_t+\delta D_t\), \(I_{t+1}=qI_t+\epsilon_2g_t\), with exact solution \(I_t=q^tI_0+\epsilon_2\sum_{k=0}^{t-1}q^{t-1-k}g_k\).
- **Sufficient growth assumptions:** \(E_t,D_t\ge0\), \(\alpha,\delta\ge0\), \(\beta>0\), \(\epsilon_2>0\), \(I_0>0\). I remains positive by induction; it need not be separately assumed non-negative.
- **Boundary tests:** beta=0 plus zero forcing gives constant I; beta<0 with 0<q<1 and zero forcing gives geometric contraction; the exact-solution formula is compared against iterative execution.
- **PR Python CI:** #47571097659 SUCCESS; log reports 44 tests, OK.
- **SHA-02 CI:** #47571097698, all five jobs SUCCESS.
- **Full-header CI:** #47571097743 SUCCESS.
- **Post-merge Python:** #47571182193 SUCCESS; log reports 44 tests, OK.
- **Evidence class:** EXECUTED_TEST / CI_PASS. Not independent mathematical review; not empirical validation; not a full-system stability theorem.


## 2026-12-07 — Repository handover refresh and CPU timing analysis R1

- **Instruction:** Kapitány requested continuation, synchronization of documentation to the current repository state, and further development.
- **Repository:** `NagyLP/ARAKR-RESEARCH`.
- **Observed master before work:** `7abafab2525dec9873071928687a59370c2f0a86` (PR #53 merge).
- **Fresh status:** PR #53 MERGED; no open PRs; GitHub Actions Python research suite #47579690397 SUCCESS; CPU timing probe smoke run #47579690386 SUCCESS (Linux/GCC and Windows/MSVC).
- **Working branch:** `research/cpu-timing-analysis-r1`, created from the observed master commit. Master was not modified directly.
- **New files:** `05_VALIDATION/analyze_cpu_timing_probe.py`; `05_VALIDATION/test_analyze_cpu_timing_probe.py`.
- **Analyzer behavior:** revalidates the probe CSV, requires contiguous sample indices and a single workload configuration, computes descriptive distribution/time-series statistics, records AUX mismatches as diagnostics, and includes SHA-256 checksums of the input CSV and metadata.
- **Local test evidence:** seven targeted unit tests passed in the development container. This local run is not a GitHub Actions result or independent review.
- **Workflow change:** `.github/workflows/cpu-timing-probe-smoke.yml` runs the analyzer and uploads the JSON report along with the CSV and sidecar.
- **Documentation synchronized on the branch:** root README, `00_COMMAND/PROJECT_STATE.md`, `00_COMMAND/PHASE_LOCKS.md`, `02_CRYPTOGRAPHY/README.md`, `02_CRYPTOGRAPHY/CPU_CLOCK_JITTER_ENTROPY_RESEARCH_R1.md`, `04_IMPLEMENTATIONS/README.md`, and `05_VALIDATION/README.md`.
- **No claims:** no ARAKR min-entropy estimate, randomness qualification, SP 800-90B assessment, user's-PC measurement, RNG, key generation, or cryptographic security claim.
- **Governance:** SHA-03, ARAKR training and final architecture acceptance remain unchanged/locked as documented.


## 2026-12-07 — PR #54 merged during documentation synchronization

- **Observed event:** the Kapitány merged PR #54 while the assistant's documentation synchronization was in progress.
- **PR #54:** `research/cpu-timing-analysis-r1`; merged to master at `b0a6b6c1feaa80115b51187006e0e866410c1466`.
- **Merged content:** `analyze_cpu_timing_probe.py`, seven unit tests, and CPU smoke workflow execution/artifact upload.
- **Validation:** PR Python #47721243715, CPU smoke #47721243467, SHA-02 #47721243554, full-header #47721243466, TupleHash #47721243506 all SUCCESS. Post-merge Python #47721259946 and CPU smoke #47721260086 SUCCESS.
- **Documentation branch:** continued from the merged head's ancestry and retains only documentation modifications relative to current master.
- **PR #55:** opened and retitled as a documentation-only synchronization; see https://github.com/NagyLP/ARAKR-RESEARCH/pull/55.
- **PR #55 last observed CI:** Python #47721362265 SUCCESS; SHA-02 #47721362214 SUCCESS; full-header #47721362329 SUCCESS; TupleHash #47721362258 SUCCESS; Linux/GCC CPU smoke sub-job SUCCESS; Windows/MSVC sub-job still in progress at that read.
- **No merge action taken on PR #55.**


## 2026-12-07 — PR #56 merged and documentation synchronization restarted

- **Observed master:** `bf0bec043ee8b096ae785f27b6f88520150b7138`.
- **PR #56:** merged by the repository owner into master. Added strict CPU timing sidecar validation and CSV/metadata cross-checks, plus five regression cases (12 analyzer tests total).
- **PR #56 CI:** Python #47721859201, CPU timing #47721859131 (Linux/GCC and Windows/MSVC), SHA-02 #47721859178, full-header #47721859093, TupleHash #47721859142 — all SUCCESS.
- **PR #55:** superseded after master advanced; the branch did not include PR #56's merged analyzer hardening.
- **Documentation branch:** `research/docs-sync-r2`, created from current master `bf0bec043ee8b096ae785f27b6f88520150b7138`. The current documentation is being replayed onto this clean base without force-push or history rewrite.
- **PR #57:** new documentation-only synchronization, based on the verified current master.
- **Governance:** no phase locks or agent authorizations changed; SHA-03 and ARAKR training remain locked.


## 2026-12-07 — PR #57 merged; documentation follow-up moved to PR #58

- **Observed master:** `d3afbd712d79558a8db9eeae476dd4952907ee6b`.
- **PR #57:** merged by the repository owner. It updated root README, project state, command log and phase-lock documentation after PR #56.
- **PR #57 CI:** Python #47722153429, CPU timing #47722153442, SHA-02 #47722153472, full-header #47722153540, TupleHash #47722153512 — all SUCCESS.
- **PR #55:** closed without merging as superseded; no stale branch history was forced into master.
- **PR #58 branch:** `research/docs-sync-r3`, created from master `d3afbd712d79558a8db9eeae476dd4952907ee6b`.
- **Documentation refreshed:** root README, project-state record, phase-lock record, command log, CPU-jitter research note, cryptography index, implementation index and validation README.
- **Code status:** CPU analyzer and its 12 targeted tests remain on master from PR #54/#56. This PR changes documentation only.
- **Governance:** SHA-03 and ARAKR training remain LOCKED; final architecture remains NOT ACCEPTED.


## 2026-12-07 — PR #58 merge verified; longer-horizon roadmap restored

- **Verified master baseline:** `b404cd59812246f8159900668a76063a59162151`, merge commit for [PR #58](https://github.com/NagyLP/ARAKR-RESEARCH/pull/58), observed at 2026-12-07 00:27 Europe/Budapest.
- **PR #58 scope:** documentation-only refresh of the root README, project-state/phase-lock/command records, CPU-jitter research note, cryptography index, implementation index and validation README.
- **PR #58 workflow read-back:** Python research runs #475 and #476 SUCCESS; CPU timing run #72 SUCCESS; CPU timing run #73 IN_PROGRESS at the recorded snapshot. The in-progress check is not reported as passed.
- **Documentation discrepancy identified:** the PR #58 merge left self-referential PR #58 status text and a PR #57 master baseline in status documents. The root dashboard retained all five longer-horizon rows, while the proposal index omitted direct oscillator/PLL, AI-generated public parameters and integrated AI–GI–CRYPTO architecture.
- **Correction prepared on a separate branch:** `research/docs-sync-after-pr58-r1`. Scope: synchronize baseline/status, correct escaped Markdown in the validation index, restore the five workstreams to the proposal index, and add `09_RESEARCH_PROPOSALS/ARAKR_RESEARCH_ROADMAP_R1.md`.
- **Research status boundary:** no new experiment or entropy assessment is claimed by this documentation work. Issues #4, #5 and #7 remain OPEN / UNASSIGNED.
- **Governance:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture NOT ACCEPTED. No lock or agent authorization changed.


## 2026-12-07 — Documentation correction branch read-back

- **Branch:** `research/docs-sync-after-pr58-r1`, created from PR #58 merge baseline `b404cd59812246f8159900668a76063a59162151`.
- **File commits:** roadmap `4ae98fd1a6d2beed653da3054d7092c89de07fef`; root README `afafacb43b02a95d4164a6945cd0fd65bb686243`; project state `7fc3cb398c8135b89a44eca2b043a16de1a7065a`; phase locks `ff23f3b9c0026f6c071294ef5bf03b6034a0ab27`; validation index `3306afa95e6c2cb4f857d87ed66f9dbfae233186`; proposal index `215bbb8d7cf754a2606135318849b29054ed0f1b`; AI parameter index `8e73ef8df453fb5b79ec3677cfec866252c2851b`; cryptography index `03413e3ad3f3804174e6b9d11af03a8ea18c09de`.
- **Read-back:** all nine affected paths, including the new roadmap and command log, fetched successfully. The five long-horizon workstreams are present in both the root dashboard and proposal index.
- **PR #58 final CI read-back:** Python runs #475/#476 SUCCESS; CPU timing runs #72/#73 SUCCESS.
- **No code or research-result changes:** the correction is documentation/index/roadmap only. No new measurement, cryptographic result, or independent review is claimed.
- **Governance unchanged:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture NOT ACCEPTED.


## 2026-12-07 — SHA-02 Core-internal C1 midstate verified; PR #61 ready for merge

- **Kapitány authorization:** explicit Pull–Compare–MERGE for SHA-02.
- **Pinned upstream:** Bitcoin Core v27.0 `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.
- **PR:** [#61](https://github.com/NagyLP/ARAKR-RESEARCH/pull/61), branch `research/sha02-core-midstate-r1`.
- **C1 test:** dedicated workflow [#47725518058](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47725518058) SUCCESS. Pinned Core `CSHA256` internal state after the first 64 Genesis header bytes returned C1 exactly; the one-shot and 13+51 byte buffered paths matched.
- **Full SHA-02 PR checks:** SHA-02 Bitcoin Core reference #99, full CBlockHeader integration #79, Python suite #508, TupleHash cross-check #29, CPU timing smoke #105 (Linux/GCC and Windows/MSVC) all SUCCESS.
- **192-round trace:** existing deterministic CSV/JSONL archive and C++ cross-check reran successfully in #99. No claim is made that this generated trace is the separate historic R8 record.
- **Documentation corrections:** the source audit now states that the 192-round archive exists and that C1 has a direct Core-internal test result; historical R8 provenance and independent Issue #7 review remain open.
- **Estimate:** SHA-02 work-package completion updated from 80% to 82%; not a security score or production-readiness claim.
- **Agent attempts:** @copilot Wave 1 prompt posted to Issue #7 and Wave 2 review prompt posted to PR #61. No Copilot session/assignment was confirmed; the GitHub assignee API returned 403. No active agent is claimed.
- **Governance:** SHA-03 remains LOCKED; ARAKR training remains LOCKED; final architecture remains NOT ACCEPTED. No new custom agent was created or activated.


## 2026-12-07 — PR #61 merged; SHA-02 C1 evidence committed to master

- **PR:** [#61 — SHA-02: verify C1 from pinned Bitcoin Core internal midstate](https://github.com/NagyLP/ARAKR-RESEARCH/pull/61).
- **Merge commit:** `7a5d7df7f710898b56000cf084efbde30723f9c1`.
- **Final PR head:** `98278bfadcfe8b1464eb04d96e75a12521c3145c`.
- **Merge authorization:** Kapitány explicitly authorized Pull–Compare–MERGE; the PR received the requested `Comment => MERGE` status comment before merge.
- **Pull / compare:** branch was reviewed against current master. GitHub reported the PR mergeable with no conflicts.
- **C1:** pinned Bitcoin Core v27.0 internal chaining state passed in C1 workflow #25; both one-shot and 13+51 buffered writes matched MASTER-R1 C1 exactly.
- **All PR checks:** C1 #25, SHA-02 Core #103, full CBlockHeader #83, Python #519, TupleHash #33 and CPU timing #116 all SUCCESS. Linux/GCC and Windows/MSVC CPU smoke both passed.
- **Post-merge checks:** Python suite #520 SUCCESS and CPU timing smoke #117 SUCCESS.
- **SHA-02 estimate:** 82% scoped work-package completion; independent source audit Issue #7 and historic R8 provenance remain open.
- **Copilot waves:** Wave 1 prompt on Issue #7 and Wave 2 review prompt on PR #61 were posted. No agent session or independent review was confirmed; the assignee API returned 403. No active Copilot session is claimed.
- **Governance unchanged:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture NOT ACCEPTED; no new custom agent was created or activated.


## 2026-12-07 — ISR01 fixed-round inversion and trace-schema implementation

- **Instruction:** Kapitány supplied `TRACE_FORMAT.md`, `ROUND_INVERSION_PROOF.md`, and a 17-claim register in the task message, and requested a deep audit and repository update.
- **Verified master baseline:** `df82cd39c1e0ac61adbd4553e864e0855f95ee7d` (PR #63); branch `research/isr01-round-inversion-trace-r1`.
- **Proof correction:** the inverse for one SHA-256 round is valid when W and K are fixed; composition proves the fixed-schedule 64-round working-state map is bijective. The prior inference from fixed-operand feed-forward addition to complete compression bijectivity was invalid because the final working state depends on the initial chaining state. CL-007 is OPEN_NOT_PROVEN.
- **Code added:** fixed-W/K forward and inverse round functions, fixed-schedule inverse, reference SHA-256 compression/digest, ISR01-1.0 Genesis run generator and fail-fast validator.
- **Tests:** 9 round/digest/Genesis tests and 4 ISR01 schema/integrity tests passed locally. This is not an independent mathematical review.
- **Artifacts/documents added:** `ROUND_INVERSION_PROOF.md`, `TRACE_FORMAT.md`, `ISR01_CLAIM_REGISTER.csv`, Python implementation, tests and execution report.
- **Existing 192-round archive:** retained unchanged; it is not historical R8 recovery or a direct Bitcoin Core internal 192-round dump.
- **C1 status correction:** the pinned Core internal C1 readback was already executed successfully in PR #61; the old cryptography index incorrectly still listed it as pending and is corrected here.
- **Master:** unchanged. PR-head Actions and independent review remain pending. SHA-03 and ARAKR training locks remain unchanged; final architecture remains NOT ACCEPTED.


## 2026-12-07 — PR #64 merge and Python CI dependency correction

- PR #64 (`ISR01: add fixed-round inverse proof, tests and trace schema`) was merged by repository owner NagyLP; verified merge commit `0b9b1568f9bc7fd046d40489c0a2609b61bf4468`. The assistant did not invoke the merge endpoint.
- Initial PR CI Python run `47928776876` failed at test-module import because `numpy` was missing for the pre-existing pytest-style scalar-tensor test module added in PR #63. The ISR01 unit tests passed.
- Follow-up branch commit `a315b5ad688db5017ab1c86cea3232376608fc2d` pinned NumPy/pytest; push run `47929012416` passed 74 unittest-collected tests and generated/uploaded ISR01 artifact #16107323420 (192 round records; 90-day retention).
- Additional test-discovery issue found: the scalar-tensor tests are pytest-style free functions, so unittest discovery imports but does not execute them. New follow-up branch `fix/python-ci-isr01-trace-artifact` adds explicit pytest execution and accurate documentation. Its PR-head CI remains pending.
- No independent mathematical reviewer is claimed. CL-007 remains OPEN_NOT_PROVEN. SHA-03 and ARAKR training locks remain unchanged.


## 2026-12-07 — explicit pytest discovery exposes scalar-tensor numerical failure

- PR #66 [#47929456813](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929456813) installed NumPy and pytest and ran the seven pytest-style scalar-tensor test functions, which `unittest discover` had not executed.
- Result: unittest portion 74/74 passed; pytest portion **6 passed, 1 failed**. Failing test `test_evolve_field_no_nan_or_inf` reaches Inf under its pinned seed/parameters.
- Source/code audit: the spec field equation and homogeneous ODE's deterministic signs appear inconsistent under conventional metric signature (-+++), but no signature or full coupling normalization is declared. `landau_noise()` generates a symmetric Cauchy proxy, not an exact Landau variate.
- Issue #67 opened with the derivation questions and acceptance gates. No speculative scalar-tensor source/code change, clipping, test skip or threshold weakening has been made.
- PR #66 converted to Draft / Blocked. Its non-Python checks succeeded: SHA-02 reference #47929456787, full-header integration #47929457015, TupleHash #47929456839, CPU smoke #47929456825.
- Master remains `0b9b1568f9bc7fd046d40489c0a2609b61bf4468`. ISR01 implementation and trace archive remain merged via PR #64; CL-007 and independent proof review remain open.


## 2026-12-07 — PR #66 merged; master Python CI failure recorded

- PR #66 (`CI: install NumPy and execute pytest-style scalar tests`) is reported by GitHub as **merged by NagyLP** at `2026-12-07T22:07:06Z`; merge commit `2e64901f185bb6ea024f10278e1ed5dd15c5d7cb`. The assistant did not invoke the merge endpoint. The exact trigger is not inferred from the available metadata.
- Master push Python run [#47930512450](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512450) FAILED at the explicit pytest scalar-tensor test (same 6 passed / 1 failed as run #47930214472). Master CPU smoke [#47930512358](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512358) SUCCESS.
- The full independent model-audit findings are in [Issue #67](https://github.com/NagyLP/ARAKR-RESEARCH/issues/67): `1/(8πG)` scalar-coupling normalization mismatch unless redefined; missing `(1+ξF²)Gμν` and derivative terms in metric field equation; Λ in field equation but not written action; incomplete Bianchi/conservation claim; metric signature ambiguity; Cauchy proxy mislabeled as Landau noise.
- No scalar-tensor model/code/test change is merged; the failure is left visible. User/model decision and independent action variation remain required.
- The ISR01 feature work and trace bundle remain merged. CL-007 remains OPEN_NOT_PROVEN and external proof review remains pending.


## 2026-12-07 — PR #68 documentation sync and post-merge CI

- PR #68 synchronized the post-PR #66 state and recorded the NIST FIPS 180-4 publication-status check. It was merged by rebase at 2026-12-07T22:14:07Z; resulting master HEAD: 0d6c9a84d3db949f07f7934fcaea9779b6711f3a.
- PR-head validation: Python #47931647444 FAILED on the known scalar-tensor runaway (6 passed / 1 failed); TupleHash #47931647458, SHA-02 Core reference #47931647492, full CBlockHeader #47931647481, and CPU smoke #47931647413 SUCCESS.
- Post-merge master Python run #47931825055 FAILED at the explicit pytest scalar-tensor step; dependency installation and 74 unittest-discovered tests passed. The test produced non-finite Inf values; ISR01 trace-generation/upload steps were skipped.
- Post-merge master CPU smoke #47931824865 SUCCESS on Linux/GCC and Windows/MSVC.
- Previously uploaded ISR01 artifact #16107323420 remains the artifact from successful run #47929012416; run #47931825055 did not regenerate it.
- Issue #67 remains OPEN; no scalar-tensor model/code/test change was made. CL-007 remains OPEN_NOT_PROVEN and independent SHA-256 inverse proof review remains pending.
- NIST reference update: current checked NIST publications index lists FIPS 180-4 as Final and contains no published FIPS 180-5 replacement; the 2023 revision announcement is not an issued replacement.

## 2026-12-08 — ARAKR-PROP-DIM-001 approved; NORMALIZED_VARIANT_R1 registered

Exact Kapitány instruction: "Jóváhagyom az összes (5) pontot/lehetőséget a Master-re mehet mind."
Recorded interpretation: all five decision points approved; H_stability ∈ [0,1]; R1.1 refinements
(eps3 as dimensionless gain on Luck/T0; forward-Euler Luck with dt = T0 = 1 month, L(0)=0,
simultaneous updates; K>0 guard; H_stability semantics clarified in text, equation form unchanged).
Actions: proposal registered in 09_RESEARCH_PROPOSALS; GI_NORMALIZED_VARIANT_R1.md,
docs/PHILOSOPHY.md, gi_dimensional_probe.py and 14 regression tests added.
Sandbox execution: 14/14 PASS (Python 3.10.9, NumPy 2.2.6, pytest 7.4.4); CI re-run on PR.
Locks unchanged: SHA-03 LOCKED; ARAKR training LOCKED; no new agent profiles; final architecture
NOT accepted. Independent review: Issue #5 remains open; this record is not independent verification.


## 2026-12-13 — CL-007 explicit r=1,2,3 elimination cascade

- Added 04_IMPLEMENTATIONS/Python/cl007_elimination.py with reconstruct(), residual() and verify_candidate(); all arithmetic is word-wise modulo 2^32 and r>=4 is explicitly unsupported.
- Added 05_VALIDATION/test_cl007_elimination_verification.py: 12 tests covering 200 random states at r=1,2,3; six edge states; full eight-word output recheck; arbitrary target/free-word tail constraints; residual identity and zero-residual equivalence; modulo-2^32 normalization; iterator schedules; malformed inputs; and forward/inverse round trips through 64 rounds.
- Push workflow run #49042104414 on source/test SHA 3c70f65914f565bc143a8f7fe5e75832ac2d9e5f: 113 unittest tests in 0.702s, OK; all 12 new tests passed; scalar-tensor, GI dimensional, CL-007 one-round and CL-007 two-round explicit pytest groups passed; ISR01 generation/upload passed.
- CPU smoke run #49042104427 passed both Windows x64/MSVC and Linux x86-64 jobs.
- Artifact #16645950969 contains the regenerated ISR01 trace bundle (192 round records, 3 compressions), size 15,752 bytes, GitHub artifact digest sha256:21c9ea4ab370aea544c91063f1bf2545e4278344ece6744a309000f86e126f44.
- The post-test branch commits up to a088bc51e1a41bde9ff939d4819c276e3da859a4 changed documentation/status only; implementation and test source files were unchanged.
- Corrected T3: the collision-difference structure is an additive subgroup of (Z/(2^32 Z))^8, not an F2 vector subspace. Corrected T5 wording: multiplication by two annihilates input bit 31 (MSB), has kernel {0,2^31}, and image even residues; this is a method-specific elimination obstruction.
- Removed the unsupported ~49-day wall-clock estimate for the 2^48 birthday heuristic. No reproducible throughput artifact was found.
- Added CL-032..CL-039. CL-033..CL-035 and CL-037 now EXECUTED_PASS; CL-038/039 have CI execution evidence; independent proof review remains pending.
- Added 10_RESEARCH_NEGATIVES with an empty register and a NOT_EXECUTED GI-NR-001 example. No hypothetical result is recorded as an experiment.
- CL-031 remains OPEN; CL-007 (full 64-round compression injectivity) remains OPEN_NOT_PROVEN.


## 2026-12-13 — PR #90 merge and post-merge verification

- PR #90 (CL-007 elimination cascade and negative-results archive) was merged by repository owner NagyLP at 2026-12-12T23:51:24Z; merge commit / current master HEAD: 2dd4e2d1e48432319f76b8a34139cc4b305d5bfe. The assistant did not invoke the merge endpoint.
- PR validation: Python #49042426318 SUCCESS; SHA-02 Core reference #49042426273 all five jobs SUCCESS; full CBlockHeader #49042426239 SUCCESS; TupleHash #49042426300 SUCCESS; CPU smoke #49042426220 both Linux/Windows jobs SUCCESS.
- Post-merge master Python #49042439485 SUCCESS: 113 unittest tests in 0.680s, OK; all 12 new elimination tests passed; scalar-tensor, GI-dimensional, CL-007 one-round and CL-007 two-round explicit pytest groups passed; ISR01 192-record generation/upload passed.
- Post-merge master CPU smoke #49042439386 SUCCESS: Linux x86-64 build/structural smoke and Windows x64/MSVC build/CLI passed.
- New post-merge ISR01 artifact #16646200830: 15,752 bytes; GitHub digest sha256:754667c265effa7d4f51bdbf102c2f7d75d1778394ccaeb6d794e2c7329acd0a; expires 2027-03-12.
- Issue #7 remains OPEN / UNASSIGNED; comment #7662319627 extends its independent-review scope to the r=1,2,3 elimination cascade and T3 subgroup correction.
- No r=3 collision is claimed. CL-031 remains OPEN; full CL-007 64-round compression injectivity remains OPEN_NOT_PROVEN. Supplied review note is PRELIMINARY / NOT INDEPENDENTLY CERTIFIED.


## 2026-12-13 — CL-007 10,000-sample stress audit

- Why 200 remained: fast deterministic regression, not a mathematically justified sufficiency threshold. It stays for rapid feedback.
- Added separate CI step: 10,000 iterations per supported depth r=1,2,3, seed 20261210.
- Run #49043850408 on 6ab9c791bcdb793be6e0e8e90b162017fdd3eb55: 113 unittest tests in 0.405s, OK.
- r=1: reconstruction 10,000/10,000; tail 10,000/10,000; residual 20,000/20,000; PASS.
- r=2: reconstruction 10,000/10,000; tail 10,000/10,000; residual 20,000/20,000; PASS.
- r=3: reconstruction 10,000/10,000; tail 10,000/10,000; residual 20,000/20,000; PASS.
- 30,000 known-preimage reconstructions; 30,000 arbitrary target/free-word cases; 60,000 residual checks total.
- CPU #49043850437: SUCCESS, Linux and Windows. ISR01 artifact #16645758188 uploaded.
- CL-040 upgraded to EXECUTED_PASS, independent review pending.
- No universal proof, no r=3 collision search and no change to CL-031 / CL-007 openness.



## 2026-12-13 — PR #92 merge and 10k stress post-merge verification

- PR #92, title: test(crypto): add 10k CL-007 elimination stress audit; squash merge commit 40c30a901a177448a9b78e2db9503090055baa8c.
- Current master HEAD verified at 40c30a901a177448a9b78e2db9503090055baa8c.
- PR Python #49044005750 SUCCESS; post-merge master Python #49044085971 SUCCESS.
- Both Python runs: 113 unittest tests, OK; explicit 10k per-depth audit: r=1,2,3 each 10,000/10,000 reconstruction, 10,000/10,000 eliminated-tail and 20,000/20,000 residual checks; AUDIT: PASS.
- PR CPU #49044005744 and post-merge CPU #49044086054 SUCCESS on Linux and Windows/MSVC.
- SHA-02 reference #49044005791 all 5 jobs SUCCESS; full CBlockHeader #49044005752 SUCCESS; TupleHash #49044005751 SUCCESS.
- Post-merge ISR01 artifact #16645379392, 15,753 bytes, GitHub digest sha256:19ae9bcada0979050612186b01c8bab12a9c2ba1be4a83561468bac0cd7aa178.
- CL-040 EXECUTED_PASS; independent review pending.
- 200 remains the quick regression sample; 10,000 per depth is the extended deterministic stress test. Neither sample count substitutes for a symbolic proof.



## 2026-12-13 — PR #93 status synchronization and PR #94 identifiability proposal

- PR #93 merge commit: 8b60a7c7e2639e966c4e19a30b6efc6dc62adc89; post-merge Python #49044276197 and CPU #49044276162 both SUCCESS.
- PR #94 (ARAKR-PROP-IDENT-001) was merged by repository owner NagyLP at 2026-12-13T00:13:31Z; merge commit/current master: 836fff1809b14b3f17e6345964ac426d68b86f09.
- PR #94 Python #49044408951, SHA-02 #49044408950, full CBlockHeader #49044408988, TupleHash #49044408956, CPU #49044408967 all SUCCESS.
- Post-merge master Python #49044457957 SUCCESS: 113 tests in 0.667s, OK; 10k audit per r=1,2,3 each 10k/10k reconstruction, 10k/10k tail and 20k/20k residual checks; AUDIT: PASS.
- Post-merge CPU #49044457939 SUCCESS on Linux and Windows/MSVC.
- Post-merge artifact #16646955556, size 15,751 bytes, GitHub digest sha256:b7bb0201ac40526859a9f1905b9633d17a626c731e432f17b0fefa9749d393b9.
- PR #94 is a proposal specification only, not implementation. It introduces preimage-fiber and property-wise identifiability definitions, exact ambiguity queries and an UNKNOWN state. No solver API exists.
- CL-031 remains OPEN; full CL-007 remains OPEN_NOT_PROVEN.



## 2026-12-13 — PR #95 and final master verification

- PR #95 squash merge commit: b97d40a563cde27a4633c0679fc507d0765bb321.
- PR checks: Python #49044612709, CPU #49044612775, SHA-02 reference #49044612741, CBlockHeader #49044612751, TupleHash #49044612732 all SUCCESS.
- Post-merge master Python #49044682475: 113 tests in 0.718s, OK; r=1,2,3 each 10k/10k reconstruction, 10k/10k eliminated-tail and 20k/20k residual checks; AUDIT: PASS.
- Post-merge master CPU #49044682938: SUCCESS, Linux and Windows/MSVC.
- ISR01 artifact #16646850945, size 15,753 bytes; GitHub digest sha256:5e40e2b1cdba96cc90fd6708b031ad7034a005f708dacfc3c6072a7c7a05c859.
- PR #95 closed/merged; no open PR at verification.
- General reconstruction/identifiability framework is documented in 09_RESEARCH_PROPOSALS/ARAKR_IDENTIFIABILITY_ANALYZER_R1.md as PROPOSED / NOT IMPLEMENTED.
- No per-word solver classification or r=3 collision is claimed. CL-031 remains OPEN; CL-007 remains OPEN_NOT_PROVEN.



## 2026-12-13 — Kapitány instruction: mandatory use of existing negative-results archive

- **Instruction:** Kapitány directed that the existing 10_RESEARCH_NEGATIVES/ archive be made mandatory across all ARAKR research tracks.
- **Rule file:** 00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md.
- **Canonical archive:** 10_RESEARCH_NEGATIVES/README.md; 10_RESEARCH_NEGATIVES/NEGATIVE_RESULTS_REGISTER.csv; 10_RESEARCH_NEGATIVES/NEGATIVE_RESULT_TEMPLATE.md; 10_RESEARCH_NEGATIVES/examples/EXAMPLE_GI-NR-001_NOT_EXECUTED.md.
- **No duplicate:** no second negative-results archive, parallel register or replacement template is authorized or created.
- **Semantics:** keep the existing NR-01..NR-07 taxonomy and separate the four dispositions SCIENTIFIC_RESULT, TECHNICAL_FAILURE, INCONCLUSIVE and NOT_A_RESULT. GI-NR-001 remains an unexecuted illustration and is not entered into the CSV register.
- **Governance:** SHA-03 and ARAKR training remain LOCKED; no phase opened; no new agent created/activated; final architecture not accepted.

## 2026-12-13 — PR #99: finite-fiber Z3 adapter and initial CI failure

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/99
- **Merge commit:** 4f7f2e9e8ed2adf628fcd26d21867abea60f4213.
- **Merged paths:** 00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md; 04_IMPLEMENTATIONS/Python/finite_fiber_z3.py; 04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py; 05_VALIDATION/test_finite_fiber_z3.py.
- **Model scope:** finite Cartesian products of integer domains; the Z3 adapter enumerates complete fixed-output fibers through model-blocking, performs property ambiguity and global injectivity queries, and checks SAT witnesses through the Python forward function.
- **Theory limit:** this is a finite integer-arithmetic toy adapter; it is not the CL-007 SHA-256 32-bit bit-vector model.
- **Failed CI run:** Python Actions #49048724111, https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49048724111.
- **Exact failure:** unittest import error, ModuleNotFoundError: No module named z3; 127 tests attempted; no Z3 query executed.
- **Classification:** TECHNICAL_FAILURE, not a scientific negative result and not NR-01..NR-07. The failed run and its log are preserved.
- **Cause:** z3-solver was not installed in the Python CI workflow. The implementation and tests must not be marked EXECUTED_PASS on this run.

## 2026-12-13 — PR #100: Z3 dependency correction and successful validation

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/100
- **Base:** 4f7f2e9e8ed2adf628fcd26d21867abea60f4213.
- **Head tested:** 9e28e7174f017a931cbaf848cea67c0dfe50c808.
- **Merge commit / master:** 0b4f6bdc129f71ac23aa05570b72eed33ba77130.
- **Workflow file:** .github/workflows/python-research-tests.yml.
- **Correction:** pin z3-solver==5.5.0.0 and execute 04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py in a dedicated CI step.
- **Python PR:** run #49049104264, 138 tests, 0.735 s, OK; Z3 demo and CL-007 10k-per-depth audit PASS.
- **Python master:** run #49049108921, 138 tests, 0.829 s, OK; Z3 demo and CL-007 10k-per-depth audit PASS.
- **Toy fiber comparison:** observations 0,1,2 each returned three Z3 models matching the exhaustive reference; observation 9 returned UNSAT and empty fiber. All comparisons MATCH and complete=true.
- **Property classification:** for target (1,), a=AMBIGUOUS, b=AMBIGUOUS, (a+b) mod 3=UNIQUE.
- **Toy non-injectivity witness:** ((1,1),(2,0)), common output 2. This only proves non-injectivity of the declared Z3 x Z3 toy map, not any SHA-256 property.
- **CPU PR/master:** #49049104245 and #49049108847 both SUCCESS on Linux/GCC and Windows/MSVC.
- **Other PR checks:** SHA-02 #49049104205, CBlockHeader #49049104222 and TupleHash #49049104253 all SUCCESS.
- **Interpretation:** solver/exhaustive equivalence is executed and passed for this toy model. Independent model review remains pending. No CL-007 bit-vector query, r=3 collision or 64-round injectivity result has been produced.


## 2026-12-13 — PR #102: CL-007 32-bit BitVec forward-model implementation and CI

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/102
- **Branch:** research/cl007-bitvector-r1.
- **PR head tested:** ae9a1f20422f052daaa3b6f462afadf262cc0da2.
- **Merge commit / master:** 863bbe47a2b6651a4136a01d15f48dde5461f1b7.
- **Full implementation path:** 04_IMPLEMENTATIONS/Python/cl007_bitvector.py.
- **Demo:** 04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py.
- **Tests:** 05_VALIDATION/test_cl007_bitvector.py.
- **Specification:** 05_VALIDATION/CL007_BITVECTOR_MODEL_R1.md.
- **Python reference:** 04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py.
- **Workflow:** .github/workflows/python-research-tests.yml.
- **Z3 package:** z3-solver==5.5.0.0; runtime engine 5.5.0; CI interpreter CPython 3.13.18.
- **PR Python Actions:** #49050227988, https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050227988 — SUCCESS; 147 tests in 1.445 seconds, OK.
- **Post-merge master Python Actions:** #49050310446, https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050310446 — SUCCESS; 147 tests in 1.384 seconds, OK.
- **PR CPU Actions:** #49050228145, https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050228145 — SUCCESS; Linux/GCC and Windows/MSVC.
- **Post-merge master CPU Actions:** #49050310448, https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49050310448 — SUCCESS; Linux/GCC and Windows/MSVC.
- **Other PR checks:** SHA-02 #49050227990; CBlockHeader #49050228029; TupleHash #49050228043 — all SUCCESS.
- **Forward model:** deterministic seed 20261213, fixed 64-word abc schedule; r=1,2,3 six states each; r=64 two states. All eight 32-bit output words matched the Python compress_r() reference; BITVECTOR_MODEL_AUDIT: PASS.
- **Archived r=1/r=2 collision-pair formula checks:** existing alternate states were explicitly pinned in each query. Both were SAT and passed Python plus symbolic recompression. r=1 formula SHA-256 b3a09ec3dbd1a7f256f628295ef739ae8d4110674861d6ab7f30c6f2822e3995; r=2 formula SHA-256 1e3557aee32c90cda6a7f6acd1d1d7dee3d64f8fac026ae17940e3d390835d53. They are accepted archived witnesses, not new unconstrained discoveries.
- **Existing CL-007 stress audit:** r=1,2,3 each PASS in PR and master. At every depth: 10,000 known-preimage reconstructions; 10,000 eliminated-tail checks; 20,000 residual checks.
- **Interpretation:** fixed-W/K free-start compression only. Message schedule expansion is not modeled. No SHA-256 digest/message collision claim.
- **Non-claims:** no unconstrained r=1/r=2 search; no r=3 collision search; no full 64-round injectivity query. R3_COLLISION_SEARCH and 64_ROUND_INJECTIVITY_QUERY printed NOT RUN.
- **Independent review:** PENDING. CL-031 OPEN; full CL-007 64-round compression injectivity OPEN_NOT_PROVEN.
- **Next gate:** independent review, then unconstrained r=1/r=2 fixed-target alternate-preimage queries. Only after these gates should the r=3 fixed-target two-state query proceed.


## 2026-12-13 — Kapitány utasítás: CL-007 differenciális és kétirányú motor

- **Instruction:** Kapitány ordered the differential-state, differential solver and backward/bidirectional engine to be added to the repository and READMEs.
- **Base master:** `e311899e13a2d9c2cc8234a02bf42f0eea0146fb`.
- **Branch / PR:** `research/cl007-differential-bidirectional-r1`; [PR #104](https://github.com/NagyLP/ARAKR-RESEARCH/pull/104).
- **New code:** `04_IMPLEMENTATIONS/Python/cl007_differential.py`; `04_IMPLEMENTATIONS/Python/cl007_bidirectional.py`; `04_IMPLEMENTATIONS/Python/cl007_differential_demo.py`.
- **New mathematical specification:** `09_RESEARCH_PROPOSALS/CL007_DIFFERENTIAL_BIDIRECTIONAL_SEARCH_R1.md`.
- **Bitcoin reference:** `02_CRYPTOGRAPHY/BITCOIN_ECDLP_AND_POINCARE_DISTINCTION_R1.md`.
- **Validation:** `05_VALIDATION/test_cl007_differential_bidirectional.py`; `05_VALIDATION/CL007_DIFFERENTIAL_BIDIRECTIONAL_R1.md`; `05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`.
- **Exact differential identity:** (C_r(H+\Delta)-C_r(H)=\Delta+P_r(H+\Delta)-P_r(H)). Therefore collision is equivalent to (P_r(H+\Delta)-P_r(H)=-\Delta) modulo 2^32.
- **Bidirectional equation:** (P_{0:m}(H)=P_{m:r}^{-1}(C-H)), exact for fixed W/K; the split is not a claimed classical MITM speedup.
- **Unpinned search results:** r=1 collision found in 30.428 ms; r=2 in 4,084.922 ms, for the fixed padded-`abc` schedule. Formula hashes and full witnesses are in `CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`.
- **Independent verification:** both new witnesses recompressed by `sha256_round_inverse.py` and the Z3 BitVec model in `cl007_bitvector.py`; both PASS. canonical Actions run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237); exact formula archive [#16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326).
- **Regression:** canonical push run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237) executed 159 tests, SUCCESS; Boolean derivative, witness regression, BitVec demo and 10k elimination stress all PASS. The subsequent Boolean derivative test and exact formula artifact are included in the currently running latest-head CI.
- **Timeouts retained:** direct target and bidirectional midpoint queries returned UNKNOWN / timeout at 10 s. This is not UNSAT.
- **Limits:** no r=3 search; no 64-round compression injectivity query; no message/digest collision or Bitcoin key-recovery result. Independent mathematical review remains pending.
- **Technical failure preserved:** intermediate commit f8d012... had a test NameError (MASK32 import missing); classified as a test-code technical failure, corrected in f932716... and the corrected PR CI passed. No negative archive entry was created for it.
- **Governance:** SHA-03 and ARAKR training remain LOCKED; no agents activated; final architecture remains with Kapitány. The canonical `10_RESEARCH_NEGATIVES/` archive is unchanged.


## 2026-12-13 — PR #104 MERGED

- **PR:** [#104 — CL-007: add Boolean differential and bidirectional search engines](https://github.com/NagyLP/ARAKR-RESEARCH/pull/104).
- **State:** CLOSED / MERGED.
- **Merge commit:** `6a860adf36af35b27a53adeea77b1b0a10296577`.
- **Target:** `master`, whose pre-merge base was `e311899e13a2d9c2cc8234a02bf42f0eea0146fb`.
- **PR validation:** all PR jobs passed (159 Python tests, CPU Linux/GCC and Windows/MSVC, SHA-02 Bitcoin Core, CBlockHeader integration and TupleHash).
- **Research artifact:** [Actions run #49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237), [CL-007 formula archive #16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326); six formula SHA-256 values were checked against downloaded formula contents. ZIP digest matched GitHub's reported digest.
- **Post-merge master CI:** Python run [#49054641895](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895) SUCCESS (159 tests, BitVec audit and 10k r=1/r=2/r=3 stress PASS); CPU run [#49054641750](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641750) SUCCESS.

- **Additional post-merge r=2 witness:** master run #49054641895 returned a second, distinct r=2 T3 collision pair for the same fixed padded-abc schedule in 4,805.499 ms. Formula SHA-256 remains `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`; the independent Python-round and Z3 BitVec checks passed. Full H1/H2/Delta/output vector is archived in `05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`.
- **Master formula artifact:** [#16650694181](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895/artifacts/16650694181), 13 entries. All six SMT-LIB formula hashes match JSON metadata. Downloaded ZIP SHA-256 `787024ab4104b6c543544d760c79559fa388d0acaae7d024bb338f29a2d32aae`, matching the digest from GitHub Actions.
- **Open research gates:** independent T1-T5/differential-model review; r=3 not run; 64-round injectivity remains OPEN_NOT_PROVEN.
- **Governance:** SHA-03 and ARAKR training remain LOCKED; no agents activated; final architecture remains with Kapitány; `10_RESEARCH_NEGATIVES/` unchanged.


## 2026-12-13 — PR #105 MERGED

- **PR:** [#105 — Docs: record PR #104 merge state](https://github.com/NagyLP/ARAKR-RESEARCH/pull/105).
- **State:** CLOSED / MERGED.
- **Merge commit:** `2602d362fe20e23ce280e2bbccd69a78c7f04ae6`.
- **Base:** PR #104 merge commit `6a860adf36af35b27a53adeea77b1b0a10296577`.
- **Changes:** documentation-only synchronization; root README, PROJECT_STATE and COMMAND_LOG now identify PR #104 as merged and record master validation.
- **PR checks:** Python suite, CPU Linux/GCC, Windows/MSVC, SHA-02, CBlockHeader and TupleHash all passed.
- **No implementation or cryptographic formula changed.** SHA-03 and ARAKR training remain LOCKED; no agents activated; canonical negative-results archive unchanged.

## 2026-12-13 — PR #106 MERGED

- PR: https://github.com/NagyLP/ARAKR-RESEARCH/pull/106 — Docs: archive post-merge CL-007 master witness.
- State: CLOSED / MERGED by squash. Repository rejects rebase merges (HTTP 405); squash succeeded.
- Merge commit: fbc742ae1221d38ef6884c1e68219ab39ac4ab68.
- PR-head checks: Python run #49055457798 SUCCESS (159 tests); CPU, Bitcoin Core, CBlockHeader and TupleHash all SUCCESS.
- Post-merge master: Python run #49055583380 SUCCESS (159 tests, BitVec audit, 10k elimination stress at r=1/2/3); CPU run #49055582962 SUCCESS.
- Repeated search: r=1 29.976 ms and r=2 4,090.011 ms; canonical witnesses reappeared, each passing independent Python-round and Z3 BitVec forward verification.
- Master formula archive: https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055583380/artifacts/16651900289. 13 entries; all six SMT-LIB file hashes match the respective JSON metadata; ZIP SHA-256 1701cf77b1b884bad4a66f033b213294e0b49419f1697c30052856f416934c2c, matching the GitHub Actions digest.
- Research limits: no r=3 search, no 64-round compression injectivity query, independent T1-T5/differential-model review remains pending.
- Governance: SHA-03 and ARAKR training remain LOCKED; no agents activated; final architecture remains with Kapitány; 10_RESEARCH_NEGATIVES/ unchanged.


## 2026-12-13 — PR #107 MERGED; Bitcoin ECDLP boundary clarified

- **PR:** [#107 — Docs: clarify ECDLP two-sided search and final CL-007 master run](https://github.com/NagyLP/ARAKR-RESEARCH/pull/107).
- **Merge commit:** `05a03e30e725105a004455b7eda314a08effef91`; base was PR #106 merge `fbc742ae1221d38ef6884c1e68219ab39ac4ab68`.
- **Scope:** documentation only. `BITCOIN_ECDLP_AND_POINCARE_DISTINCTION_R1.md`, crypto/root READMEs and CL-007 status/evidence documentation were updated.
- **ECDLP result:** balanced BSGS retains ~2^128 generic group work and ~2^128 stored points; Pollard rho retains ~2^128 expected group work with low memory. Parallel workers distribute work; they do not reduce the generic exponent. No private-key recovery procedure or result is claimed.

## 2026-12-13 — PR #108 superseded; PR #109 T3 convention correction MERGED

- PR #108 was opened against pre-PR #107 master `fbc742ae...`. PR #107 advanced master and created a real merge conflict. PR #108 was closed without merge; its unique T3 notation correction was carried forward on the updated master.
- **PR:** [#109 — Math docs: align CL-007 T3 delta sign convention](https://github.com/NagyLP/ARAKR-RESEARCH/pull/109).
- **Merge commit / master:** `841a6e8cda7b53cd9124cbfa03a4710252d2c49a` (squash merge).
- **Change:** T3 theorem now defines `Delta = H2 - H1 (mod 2^32)` for the ordered pair `(H1,H2)`, hence `H2 = H1 + Delta`, matching `modular_difference(left,right)`. Reversing the pair negates Delta; the additive subgroup is closed under inverses. This aligns notation and proof presentation; the underlying theorem and formulas are unchanged.
- **PR-head CI:** Python #49056169332, CPU #49056169341, TupleHash #49056169357, SHA-02 #49056169255 and CBlockHeader #49056169310 all SUCCESS.
- **Post-merge master CI:** Python #49056297347 SUCCESS (159 tests); CPU #49056297379 SUCCESS, Linux/GCC and Windows/MSVC.
- **Post-merge Python checks:** BitVec audit PASS; r=1/r=2 differential witnesses independently recompressed with Python-round and Z3 BitVec checks; the same canonical witnesses from Sections 2–3 reappeared. Direct and midpoint fixed-target controls UNKNOWN at 10 s, not UNSAT. Elimination stress r=1/2/3 (10k each) PASS; pytest modules PASS (47,14,12,6).
- **Master CL-007 artifact:** [#16651881906](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347/artifacts/16651881906), 13 files; ZIP SHA-256 `8329ccf530d4ae7b01bc6e9a62d20b284e8af0a5afd3d4dfe965e1c8ddb41932`; 6/6 SMT-LIB hashes match the JSON `formula_sha256` values.
- **Master ISR01 artifact:** [#16651279198](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347/artifacts/16651279198), 10 files and 192 per-round trace records; ZIP SHA-256 `f9d30d7415c1249082b8a0ec5e7f15b928f3034f833b9c2773cee9bd042bab8e`; 9/9 internal checksums match.
- **Research gates:** independent review of T1–T5 and differential/midpoint semantics remains pending; no r=3 collision search or 64-round injectivity query was run. SHA-03 and ARAKR training remain LOCKED; no agents activated; canonical negative-results archive unchanged.


## 2026-12-13 — PR #110 MERGED; documentation state synchronized

- **PR:** [#110 — Docs: sync project state after PR107/109 and archive final master run](https://github.com/NagyLP/ARAKR-RESEARCH/pull/110).
- **State:** CLOSED / MERGED by squash.
- **Merge commit / current master HEAD:** `86de7e20cd5323a086f5aa6daa9d2471b33f4968`.
- **Base:** PR #109 merge commit `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`.
- **Scope:** documentation-only; 4 files (`PROJECT_STATE.md`, root `README.md`, `COMMAND_LOG.md`, `CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`). No source code, solver formula or research model changed.
- **PR checks:** Python #49056592011, CPU #49056592196, TupleHash #49056592121, SHA-02 #49056592028 and CBlockHeader #49056592025 — all SUCCESS.
- **Validation boundary:** PR #109 remains the last implementation/runtime-verified snapshot. PR #110 is a documentation sync on top of it; no post-merge push workflow was returned for the docs-only merge.


## 2026-12-13 — PR #110 post-merge master CI completed

- **Master commit:** `86de7e20cd5323a086f5aa6daa9d2471b33f4968`.
- **Python master Actions:** [#49056726171](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056726171) SUCCESS; 159 unittest tests; BitVec forward audit PASS; 10k-per-depth r=1/r=2/r=3 elimination stress PASS; pytest groups PASS (47 scalar-tensor, 14 GI dimensional, 12 CL-007 one-round, 6 CL-007 two-round); ISR01 trace bundle generated and uploaded.
- **CPU master Actions:** [#49056726160](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056726160) SUCCESS, Linux/GCC and Windows/MSVC.
- **Bounded CL-007 controls:** r=1/r=2 canonical witnesses reproduced and independently passed Python-round and Z3 BitVec forward checks. Direct fixed-target and bidirectional midpoint controls remained UNKNOWN at 10-second limits; UNKNOWN is not UNSAT.
- **Scope:** PR #110 changes were documentation-only; these post-merge workflows verify the resulting master snapshot. Last source-bearing revision remains PR #109 `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`.


## 2026-12-13 — PR #112 MERGED; bounded r=3 T3 search executed

- PR #112 merged at `9f0418146d72d7f92c582b21d6cd8f5152e607fc`.
- Fixed padded-abc W/K schedule; free-start 3-round compression; necessary T3 difference restriction; Z3 5.5.0; 60,000 ms solver timeout.
- PR run #49058242006 returned UNKNOWN/timeout at 60,008.455 ms; post-merge master run #49058607156 returned UNKNOWN/timeout at 60,011.828 ms. Neither produced a collision witness or UNSAT result.
- Python/CPU post-merge workflows passed; this validates execution, not a mathematical conclusion.

## 2026-12-13 — PR #113 closed without merge; 64r branch recovery

- PR #113 was closed without merge after its branch base became stale during recovery. The intended 64-round feature was rebuilt from the refreshed master in PR #114.
- During the initial PR #113 preparation, two files were briefly committed to the default branch because the branch parameter was omitted; commits `72fbace183f43265d3c62579fae4e30fe90aea22` and `59cb7411ea1fa54a59100ce26ef29098a24a48da` removed the incomplete files. PR #114 later restored the complete solver module, runner, tests and preregistration.
## 2026-12-13 — PR #114: CL-007 full-domain fixed-schedule 64-round query

- PR #114 merged at `fba7bb38c50394d6760ba5377a8fc0558107deca`; the source unit includes the unrestricted two-state solver, paired runner, five regression tests, preregistration and an Actions archive step.
- Master Python run #49060351343: 164 unittest tests PASS; the 64-round query returned `UNKNOWN` / timeout (Z3 5.5.0, configured 60,000 ms, elapsed 65,063.122 ms, `complete_domain_query=true`). This produced neither SAT collision witness nor UNSAT injectivity proof.
- Query archive #16653129787: GitHub ZIP digest `26d8774024587b30e0cd79243b96afa919b5c0c0bcc30382a88158a9a1920a16`; recomputed digest matched. Archived 719,331-byte SMT-LIB formula digest `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` matched the JSON and manifest.
- Related r=3 T3 differential query returned UNKNOWN/timeout after 60,013.627 ms; no collision witness. CPU run #49060351320 passed Linux/GCC and Windows/MSVC smoke jobs.
- Interpretation boundary: UNKNOWN is inconclusive; CI PASS covers test/runner/archive execution only. CL-007 remains OPEN_NOT_PROVEN; independent review remains pending; SHA-03 and ARAKR training stay LOCKED.

## 2026-12-13 — Explanation of the temporary CL-007 64r demo removal

- At commit `5a9a436bce90296d31306d3716ae8685cdb03d95`, `cl007_64r_injectivity_demo.py` and its accompanying test existed but both imported `cl007_global_injectivity.py`, which was absent from that master tree. The pair was consequently an incomplete, non-runnable implementation unit at that revision.
- Commits `72fbace183f43265d3c62579fae4e30fe90aea22` and `59cb7411ea1fa54a59100ce26ef29098a24a48da` removed the orphaned test and demo as a dependency cleanup to restore a coherent baseline. The commit subjects did not explain this dependency reason; no mathematical rejection or experimental conclusion was intended or established by those deletions.
- PR #114 later restored the complete feature, including the missing solver module and corrected regression tests. Current master contains the runner again. See `05_VALIDATION/CL007_64R_GLOBAL_QUERY_EXECUTION_REPORT_R1.md`.


## 2026-12-13 — PR #115 post-merge master push rerun; PR #116 docs reconciliation

- **PR #115:** merged at `3fd59f6940c1ee1a4be47fd7a9f9963e883e8a9a`; documentation-only.
- **Master push validation after PR #115:** Python [#49061454241](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241) SUCCESS; 164 unittest tests, BitVec audit, 10k-per-depth elimination stress and pytest groups 47/14/12/6 PASS; ISR01 trace generated. CPU [#49061453961](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061453961) SUCCESS on Linux/GCC and Windows/MSVC.
- **r=3:** T3-constrained query UNKNOWN/timeout at 60,012.554 ms; formula SHA `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80`. No r=3 witness; no UNSAT.
- **64 rounds:** unrestricted two-state fixed padded-abc query UNKNOWN/timeout at 64,371.706 ms; `complete_domain_query=true`; formula SHA `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- **Artifacts:** differential #16654266142 ZIP SHA `991ad7e3410b578f45f035d5d0d67268e79e8c60763d2ae0db89ff9a73532196`; global 64r #16653882382 ZIP SHA `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`; ISR01 #16653408637 ZIP SHA `f6f6c49183694b9a64e322a4bd6fbb96c96acaec13dfdfb812bbfee5fff9a657`. Downloaded hashes matched GitHub; formula hash matched JSON/manifest; ISR01 8/8 manifest-listed files validated; 192 records.
- **PR #116:** merged at `ce0a7f789d7ae6e3d106902fe176abbdaeb28634` after reconciling CL-007 r=3/64-round evidence with PR #115 master. Documentation only. Current docs HEAD is ce0a7f; source-bearing code remains fba7bb.
- **Interpretation:** CI PASS verifies the code/tests/artifact workflow; solver UNKNOWN does not imply UNSAT. CL-007 remains OPEN_NOT_PROVEN.

## 2026-12-13 — PR #118 merged; post-merge master verification

- **PR #118:** [Docs: record PR115 post-merge CL-007 r3 and 64-round outcomes](https://github.com/NagyLP/ARAKR-RESEARCH/pull/118), merged at `d75391906a11ea7a607f6fb690bbd10a53ca7436`; 8 files changed; documentation-only.
- **PR #117:** closed without merge. Its diverged documentation branch was not merged as a unit; relevant evidence and corrections are reconciled in this follow-up synchronization.
- **PR #115 accounting:** GitHub reports 8 commits in PR #115. The repository default-branch history at the #118 master snapshot contains 638 commits (GitHub commits API pagination: six full 100-entry pages plus 38 entries).
- **Source baseline:** last source-bearing implementation revision remains PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`. PRs #115, #116 and #118 changed documentation, not the CL-007 solver implementation.
- **Master push CI:** Python [#49063317620](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317620) SUCCESS; CPU [#49063317588](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317588) SUCCESS, including Linux/GCC and Windows/MSVC.
- **Python tests:** 164 unittest tests PASS; explicit pytest groups PASS: scalar-tensor 47, GI dimensional 14, CL-007 one-round 12, CL-007 two-round 6.
- **CL-007 elimination stress:** r=1, r=2 and r=3 each passed 10,000/10,000 reconstructions, 10,000/10,000 eliminated-tail checks and 20,000/20,000 residual checks.
- **r=1 free-start differential search:** `DIFFERENTIAL_COLLISION_FOUND`, 40.818 ms, formula SHA-256 `dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66`; independent Python round implementation and Z3 BitVec forward model both PASS.
- **r=2 free-start differential search:** `DIFFERENTIAL_COLLISION_FOUND`, 5,933.570 ms, formula SHA-256 `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`; independent Python round implementation and Z3 BitVec forward model both PASS.
- **Direct / bidirectional fixed-target controls:** UNKNOWN / timeout at approximately 10 s for r=1 and r=2. These are not UNSAT outcomes.
- **r=3 T3-constrained query:** UNKNOWN / timeout at 60,013.015 ms; formula SHA-256 `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80`; no witness and no UNSAT result.
- **Complete 64-round two-state query:** UNKNOWN / timeout at 64,861.136 ms; 512 symbolic input bits, no T3 restriction, `complete_domain_query=true`; formula SHA-256 unchanged at `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- **Toy-adapter log disambiguation:** the separate finite-state adapter's `GLOBAL INJECTIVITY: NONINJECTIVE` message belongs to its small finite toy domain, not the CL-007 SHA-256 64-round query.
- **Uploaded artifacts:** differential #16655295495 (17,358 bytes; GitHub artifact API digest `sha256:994d1267fda0ed8293dfafb6c5f3aa2c45b13bc634fe90f821fb0e18fc06caed`); global 64r #16655335732 (111,686 bytes; GitHub artifact API digest `sha256:59cd67324cbee79b3b3a520d4a71bcbf8816be76c341696a9467dbf210bf24af`); ISR01 #16654289516 (15,753 bytes; GitHub artifact API digest `sha256:4c9ac00cde4f867fb9ac95b46159bb5a17489a038b931b0b8edc2e0cd9bea8cf`). The API-reported digests are recorded; no new local ZIP rehash is claimed in this audit.
- **Scientific classification:** r=1/r=2 free-start reduced-round collision witnesses are retained; r=3 and full fixed-schedule 64-round outcomes remain INCONCLUSIVE. CL-007 remains OPEN_NOT_PROVEN. No full SHA-256 message/digest, SHA-256d, Bitcoin or ECDLP result follows.
- **Governance:** SHA-03 and ARAKR training remain LOCKED; no phase or final architecture acceptance was changed.
## Scalar–tensor status reconciliation — PR #73 / Issue #67

- Issue #67 is CLOSED / COMPLETED on GitHub.
- PR #73 merged at `6bbdfe6ecc2797644e1866330f07a9c4b1ff6a2f`; its documented changes derive the reduced scalar sign from the action under (-+++), add the reference-scale dimensional ledger, use velocity-Verlet, and preserve the old runaway path under `legacy_r1`.
- The post-PR #118 Python run #49063317620 explicitly executed `test_scalar_tensor_probe.py`: 47 passed in 0.32 s.
- This closes the implementation blocker tracked by Issue #67. It does not certify the full spatial field theory, metric variation, Noether identity or physical noise law; those remain separate research gates.


## 2026-12-13 — PR #119 master audit, rebase decision and research-discipline changes

- Audit anchor: master c376b6f327420306e6da6c3c1db6851db32f7eeb; 641 repo commits (verified through API pagination).
- PR #114 was the last source-bearing CL-007 change (fba7bb38c50394d6760ba5377a8fc0558107deca). PRs #115/#116/#118/#119 were documentation-only. PR #116 integrated the PR #115 master as a parent in commit 62257f6f7bd5...; PR #117 closed without merge. PR #119 merge commit has two parents despite the requested squash option.
- Rebase recommendation: GitHub rebase-merge is disabled. Never rewrite merged history. Rebase only a private/unmerged work branch onto current master, or rebuild/cherry-pick into a fresh branch. No PR was open at the audit start.
- Current master Python run #49064724649 and CPU run #49064724577 both SUCCESS. Python: 164 unittest, BitVec audit, 10k-per-depth elimination stress and pytest groups 47/14/12/6 PASS. Linux/GCC and Windows/MSVC build/smoke PASS.
- Latest CL-007 r=1/r=2 T3 differential queries found bounded free-start reduced-round collision witnesses and passed the independent Python-round and BitVec forward checks. r=3 T3 query UNKNOWN/timeout at 60,012.813 ms; full 64r query UNKNOWN/timeout at 65,060.890 ms. No full SHA-256/SHA-256d/Bitcoin/ECDLP claim follows.
- Artifacts: differential #16655631479 ZIP SHA 495547cf2ec5ae5ee2686988edd2ba3a2a68e75cf8c9bc5c781be213e34f5f3b; global64 #16655771059 ZIP SHA 74db479dda04124212719998981e28b2ebc836dc62ca7515c2fc1cbb585e8953; ISR01 #16655875671 API SHA 85792a56cdf87331ff89e34c3c3a4ce449982820268a96032b45d26ff2f92847. Differential and global64 ZIPs were locally rehashed; global64 SMT-LIB formula 719,331 bytes, SHA c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa.
- Formula-hash audit: current r=3 raw formula SHA 31380ddf... differs from previous 17857cada..., but after alpha-normalizing the distinct Z3 ?xNNN temporary binders in first-seen order the full SMT-LIB text is identical; same for r=2 direct and bidirectional controls. No historical hash overwritten. This is a serializer reproducibility gap requiring an additional canonical digest field/test.
- Six solver control/search outcomes from the latest run were added to the single canonical register with INCONCLUSIVE dispositions. Four r=1/r=2 fixed-target controls were not separately preregistered; this gap is disclosed, not backfilled as preregistration.
- Issue #75 returns HTTP 410 / deleted; its EFT questions remain unresolved. Issue #67 is closed, scoped to the reduced ODE implementation.
- Ruleset Elsőtiszt read: only deletion/creation rules; no PR or required status check; GitHub App and owner have always bypass. A PR workflow check can be created, but host-level mandatory enforcement must be enabled by a repository administrator. Branch protection read returned 403 for the connected integration; no ruleset write action was available.
- Added on this branch: 00_COMMAND/RESEARCH_DISCIPLINE_STANDARD_R1.md, .github/pull_request_template.md, .github/scripts/check_research_discipline.py, .github/workflows/research-discipline.yml, and 05_VALIDATION/test_research_discipline.py.
- SHA-03 and ARAKR training remain LOCKED; no agents activated; no final architecture accepted.


## 2026-12-13 — PR #120 full CI rerun (PR head aa2296e; synthetic merge ref b82d890)

- **PR head:** aa2296e0a94d31f8d274ad3d54e171d5b7df06cb. The GitHub Actions PR workflow ran the synthetic merge commit b82d89020405df2bfaeb477b69521e1600c46b04, recorded in the artifacts' source_revision field. These identifiers are different by GitHub PR-event design; neither is substituted for the other.
- **Python research suite:** [run #49141376504](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49141376504), job #151166866352 SUCCESS; **174 unittest tests PASS** (the prior 164 plus ten new discipline-gate unit tests). BitVec model audit and forward equivalence checks for r=1,2,3,64 PASS.
- **Differential controls:** r=1 collision witness found at 30.546 ms; r=2 collision witness found at 4,650.695 ms. Both passed independent round-implementation and BitVec forward verification. These remain free-start reduced-round collisions under the fixed padded-abc schedule.
- **Fixed-target controls:** direct r=1 UNKNOWN/timeout 10,002.078 ms; bidirectional r=1 m0 UNKNOWN/timeout 10,002.251 ms; direct r=2 UNKNOWN/timeout 10,010.704 ms; bidirectional r=2 m1 UNKNOWN/timeout 10,003.757 ms. These are INCONCLUSIVE, not UNSAT.
- **r=3 T3 query:** UNKNOWN/timeout 60,013.406 ms; raw formula SHA-256 17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80.
- **Full 64-round query:** UNKNOWN/timeout 64,839.250 ms; complete_domain_query=true; formula SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa; 719,331-byte SMT-LIB file. This is the same fixed padded-abc schedule query; no general SHA-256 injectivity or collision conclusion.
- **Elimination stress audit:** for r=1,2,3 each reconstruction=10,000/10,000, eliminated-tail=10,000/10,000, residual-check=20,000/20,000; all PASS.
- **Focused pytest suites:** scalar-tensor 47 passed; GI dimensional 14 passed; CL-007 one-round 12 passed; CL-007 two-round 6 passed.
- **Other PR workflows:** [TupleHash cross-check #49141376533](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49141376533), [CBlockHeader integration #49141376543](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49141376543), [Bitcoin Core v27 reference #49141376575](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49141376575), and [CPU build/smoke #49141376508](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49141376508) all SUCCESS. The SHA-02 192-round C++ cross-check, Python reference, Bitcoin Core C++ and MSVC build steps also passed.
- **PR-run artifact archives downloaded and locally rehashed:** differential #16687931509, 17,362 bytes, SHA-256 5b92fd1fb58bbb21f494fc44ac6c31b1d4db06e751077d2b2b226d7713d89e86; global64 #16686804285, 111,685 bytes, SHA-256 9580ae3f4cd59fd6c1aead77e91bdef67a930863f79ea1fd8ac2c96c10d44cc8; ISR01 #16687168195, 15,753 bytes, SHA-256 82e9ca339f72843d92f5575933641838162009fe2c4cea5ff4d85cbf84047665. All three local SHA-256 digests match the GitHub artifact API.
- **Formula serialization repeat:** raw r=3 hash in this PR run is 17857... versus 31380... in the immediately preceding master run, with unchanged CL-007 source. Likewise r=2 direct is 503c... versus 9eff..., and r=2 bidirectional is 1c9e... versus 9ea14.... A local alpha-renaming pass over the PR-run and master-run formulas, replacing distinct temporary ?xNNN binders with deterministic first-appearance names, produced byte-identical normalized text: r=3 63 binders, normalized SHA-256 60f21ad389f03abf7d5a15c9e7182fe13dc364790df33ac537fde98f103523d9; r=2 direct 24 binders, b3fbef8061672c847bbf6b088359e0a4b2740af8ccff7cb2235c3b5a17162c29; r=2 bidirectional 27 binders, 69a9e9cffc993c34cd6b3d0db8e55c393398561257e6bb98ae178b7bb6cb9fe1. This is evidence of textual alpha-renaming under the stated normalization, not proof of model correctness.
- The initial Research discipline gate run #49141376600 failed because the PR body still contained one unchecked “CI has completed” checkbox before the remaining workflows finished. After CI evidence was recorded and the PR body corrected, the final discipline run [#49142465755](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142465755) completed SUCCESS on PR head `ca47970ce85d3d26bda23eb8181170be4eea0be4`. PR #120 was then merged at `f52f8aaaadf347accbe53578a5ba5ebe491761db`; the initial failed run remains preserved as a failed first attempt, not the final gate result.



## 2026-12-13 — PR #120 merged; post-merge master CI and artifact integrity verified

- **Repository / branch:** `NagyLP/ARAKR-RESEARCH`, `master`.
- **PR:** [#120 — Governance: enforce linear PR and evidence discipline](https://github.com/NagyLP/ARAKR-RESEARCH/pull/120), CLOSED / MERGED.
- **Merge commit / master HEAD:** `f52f8aaaadf347accbe53578a5ba5ebe491761db`. PR #120's base was `c376b6f327420306e6da6c3c1db6851db32f7eeb`; the merge adds governance/documentation/validation/CI, not cryptographic or mathematical source changes.
- **Final PR discipline gate:** [run #49142465755](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142465755) SUCCESS. Earlier run #49141982460 failed on one unchecked checklist box; that failure is preserved as the initial attempt and is not represented as the final gate.
- **Post-merge Python CI:** [run #49142546438](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438), job #151170576841 SUCCESS. It ran 174 unittest tests; BitVec forward equivalence passed for r=1,2,3,64; known-pair checks passed for r=1,2; elimination stress passed for each r=1,2,3 at 10,000 reconstructions, 10,000 eliminated-tail checks and 20,000 residual checks; pytest groups passed (47 scalar-tensor, 14 GI dimensional, 12 CL-007 one-round, 6 CL-007 two-round).
- **Post-merge CPU CI:** [run #49142546419](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546419) SUCCESS; Linux build/smoke and Windows/MSVC compile/CLI smoke passed.
- **Post-merge CL-007 differential results:** r=1 `DIFFERENTIAL_COLLISION_FOUND` at 34.889 ms and r=2 `DIFFERENTIAL_COLLISION_FOUND` at 4,775.982 ms; both passed the separate Python round implementation and the Z3 BitVec forward model. These remain free-start reduced-round compression collisions under one fixed padded-`abc` schedule. Direct fixed-target r=1 UNKNOWN at 10,002.110 ms; bidirectional fixed-target r=1 midpoint m0 UNKNOWN at 10,008.509 ms; direct fixed-target r=2 UNKNOWN at 10,004.146 ms; bidirectional fixed-target r=2 midpoint m1 UNKNOWN at 10,003.043 ms. r=3 T3 query UNKNOWN at 60,012.367 ms, formula SHA-256 `3313f92113876b19c1fbf2cf7eb758a06fe27be3b823c07897bd7036541c4108`. UNKNOWN is inconclusive, not UNSAT.
- **64-round query:** complete fixed-schedule two-state query UNKNOWN/timeout at 64,552.081 ms; `complete_domain_query=true`; SMT-LIB formula 719,331 bytes, SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`. No SAT collision witness or UNSAT injectivity proof.
- **Post-merge artifact hashes — locally downloaded and rehashed:**
  - Differential archive #16687618511 — 17,382 bytes; SHA-256 `b0c0df721bb0744594fd6c93ac5b56debe7780b504b44a0720b8ec418759d35c`.
  - Global64 archive #16688282042 — 111,686 bytes; SHA-256 `66589c6ed7f76b3e5986f7531cfe283f7ffb85457fa2f2cc7cf6d50c8d5c23b6`.
  - ISR01 archive #16687943217 — 15,751 bytes; SHA-256 `40cfd1204ce36ebe8826acd9f82a39ed71abd27780074b6eacccb4557538a2c5`.
  All three locally recomputed ZIP hashes match GitHub's artifact API digests. The global64 formula member's SHA-256 matches the JSON and manifest; ISR01 manifest size/hash checks pass for all eight listed members. Its three compression JSONL traces contain 64 records each (192 total).
- **Research interpretation:** no general SHA-256 injectivity result, full SHA-256 message/digest collision, SHA-256d collision, Bitcoin attack or ECDLP result follows. r=3 and 64-round query results remain INCONCLUSIVE. CL-007 stays OPEN_NOT_PROVEN; independent mathematical review was not performed by this run.
- **Repository status at audit:** no open PRs were returned by GitHub at the time of this read. SHA-03 and ARAKR training remain LOCKED; no agents were activated; no final architecture was accepted.
- **Remaining governance limitation:** Research discipline workflow is active and passed on PR #120, but the repository ruleset still does not require this check as a mandatory non-bypassable merge gate; administrator action remains necessary.


## 2026-12-13 — PR #122 mandatory research lifecycle and evidence-continuity governance

- **Instruction:** Kapitány requested that the full iterative research cycle be introduced into the governance standard, preregistration template, testing requirements, negative-results archive, CI checks and README, including the process model and its mathematics.
- **Repository / PR:** \`NagyLP/ARAKR-RESEARCH\`, [PR #122](https://github.com/NagyLP/ARAKR-RESEARCH/pull/122), branch \`governance/research-loop-evidence-continuity-r1\`.
- **Merge status:** MERGED; squash merge commit and current master HEAD \`c7a65a60cdbafb72116694f86528eacc3d28a3e9\`. Tested PR head \`c18e7e17b76c4ae154726fb186dbc2c2f8ad207f\`; base \`26adc73f39d114c17f85f97e403623ff83e917da\`.
- **Mandatory cycle:** Adat → Mintázat → Modell → Teszt → Kritika → Új Mintázat (újraértelmezés) → Finomítás → Újabb Teszt → Új modell. The initial Test includes differential/reference tests wherever applicable; the post-refinement Newer Test is separately recorded and uses fresh holdout/external data where applicable. A holdout used to refine the model is consumed.
- **Policy/template/docs:** added \`00_COMMAND/RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md\`; bound it in \`RESEARCH_DISCIPLINE_STANDARD_R1.md\`; replaced \`docs/EXPERIMENT_TEMPLATE.md\` with pre-execution preregistration including lineage, data split, initial/newer tests, acceptance/rejection and evidence graph; updated PR template, \`05_VALIDATION/README.md\`, negative-results rule/template and root README with the process mathematics. This process model is separate from original GI dynamical equations; those equations were not modified.
- **Evidence graph:** added \`11_EVIDENCE_GRAPH/README.md\`, \`EVIDENCE_NODES.csv\`, \`EVIDENCE_EDGES.csv\`. CL-022/CL-024 traces distinguish the original discovery search from later regression runs; original campaign Run IDs and raw artifact digests remain NOT_RECORDED.
- **Negative-results archive:** appended two bounded NR-01 SCIENTIFIC_RESULT rows for CL-022 (one-round) and CL-024 (two-round). Six prior INCONCLUSIVE rows were preserved. Both new scientific records remain REVIEW_PENDING for independent mathematical review; neither is a full 64-round SHA-256/SHA-256d digest collision or general security break. The scalar-tensor R1 runaway remains a technical/model-specification defect, not NR-01.
- **CI:** \`.github/scripts/check_experiment_preregistration.py\` validates preregistration completeness and Evidence Graph references for research artifact changes, graph edge integrity and canonical negative-results CSV field/classification integrity. Regression tests are in \`05_VALIDATION/test_experiment_preregistration_gate.py\`.
- **Final PR checks — all SUCCESS:** Research discipline #49150532040; Python #49150532072 (187 unittest tests; pytest groups scalar-tensor 47, GI dimensional 14, CL-007 one-round 12, CL-007 two-round 6; 10k-per-depth r=1/2/3 elimination stress PASS); CPU #49150532102; Bitcoin Core v27 reference #49150532100; CBlockHeader #49150532047; TupleHash #49150532084.
- **CL-007 solver results from this PR run:** r=1/r=2 differential witnesses found and passed independent-round and BitVec checks; r=3 T3 query UNKNOWN/timeout at 60,162.066 ms; full fixed-schedule 64-round query UNKNOWN/timeout at 65,074.257 ms. UNKNOWN is not UNSAT. No new r=3 collision is claimed.
- **Artifacts:** differential #16691980812 / ZIP SHA-256 \`db203fe289f3edbc47bbbd17e6fca81c3522c1b5ad88dd5a8b5e007b4c77ec22\`; global64 #16691751910 / \`6474297b1685968a6ab5db0be51617cea739fca0b5ba9da1e8b3cfae36aa2184\`; ISR01 #16691746691 / \`cf95fdf881faa07ad160f5ec109d4931bf580f7090d048294f756150037b113b\`. Only the differential ZIP was downloaded and independently rehashed in this session.
- **Limitations:** independent mathematical review remains pending. Missing original CL-022/CL-024 campaign metadata is not reconstructed. CI checks structure and traceability but cannot prove scientific validity or reviewer independence. The active GitHub ruleset still requires administrator action before this workflow is a mandatory non-bypassable merge gate.
- **Phase locks:** SHA-03 LOCKED; ARAKR training LOCKED; no agents activated; final architecture acceptance not granted.
- **Post-merge workflow status at synchronization:** Python #49151336830 and CPU #49151336868 were queued; no post-merge success is claimed.

## 2026-12-13 — CL-007 complete 64-round solver repeat with five-minute limit

- **Instruction:** Kapitány requested a real test of the existing complete 64-round fixed-schedule global two-state query with a five-minute rather than one-minute Z3 timeout.
- **Preregistration:** 05_VALIDATION/CL007_64R_GLOBAL_QUERY_5MIN_PREREGISTRATION_R1.md; experiment ID ARAKR-CL007-64R-GLOBAL-5MIN-20261213; class CONFIRMATORY; cycle stage Újabb Teszt. This is a resource-bound repeat of the frozen query. No empirical holdout split applies because the input domain is an exact symbolic 512-bit pair encoding.
- **Branch / base / executed source:** branch research/cl007-64r-global-5min-20261213; created from master d803b318eacd10134ba70c096198509c62f7df1e; final tested revision 1ea525d3ffd3a69255bc821737410bd9ebaf7aa8. This run is separate from master and does not change the default branch by itself.
- **Frozen model:** 64 SHA-256 working rounds; complete padded-abc 64-word schedule and canonical K constants; 8 arbitrary 32-bit H1 words + 8 unrestricted nonzero 32-bit Delta words (512 symbolic bits); H2=H1+Delta mod 2^32; no T3 or reduced-round restriction. Only the Z3 timeout changed from 60,000 to exactly 300,000 ms; same Z3 5.5.0.
- **Actual command:** python 04_IMPLEMENTATIONS/Python/cl007_64r_injectivity_demo.py --timeout-ms 300000 --output-dir build/cl007-64r-injectivity --source-revision GITHUB_SHA.
- **Run:** [Python research suite #49152680714](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714), job #151202939496; workflow SUCCESS. CPU build/smoke [#49152680707](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680707) SUCCESS.
- **Preceding validation:** 187 unittest tests PASS; BITVECTOR_MODEL_AUDIT: PASS; extended elimination stress at r=1,2,3 each 10,000/10,000 reconstruction, 10,000/10,000 eliminated-tail and 20,000/20,000 residual checks PASS; pytest groups scalar-tensor 47, GI dimensional 14, CL-007 one-round 12, CL-007 two-round 6 all PASS.
- **Solver output:** GLOBAL_64R_TWO_STATE_QUERY: status=UNKNOWN elapsed_ms=304267.892 solver=5.5.0 formula_sha256=c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa complete_domain_query=True; timeout_ms=300000; reason_unknown=timeout. UNKNOWN is inconclusive, not UNSAT. No SAT witness, no UNSAT proof; CL-007 remains OPEN_NOT_PROVEN.
- **Timing note:** elapsed_ms includes serialization and formula digest generation plus solver check; the configured Z3 limit itself is exactly 300,000 ms.
- **Formula identity:** SMT-LIB 719,331 bytes; exact digest c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa, identical to the one-minute baseline. This confirms the encoded query did not change.
- **Artifact #16692358980:** [GitHub artifact](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714/artifacts/16692358980), ZIP 111,689 bytes; SHA-256 2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4. Downloaded and locally rehashed; ZIP digest matches GitHub. Formula member hash also recomputed and matches JSON/manifest. Report: 05_VALIDATION/CL007_64R_GLOBAL_QUERY_5MIN_EXECUTION_REPORT_R1.md.
- **Archive classification:** new CSV row CL007-64R-GLOBAL-5MIN-20261213, primary INCONCLUSIVE_SOLVER_QUERY, disposition INCONCLUSIVE, status REVIEW_PENDING. No NR-01 scientific negative is asserted. Evidence graph nodes TEST-CL007-64R-5MIN / RUN-CL007-64R-5MIN / ART-CL007-64R-5MIN now carry the actual run, status and digests.
- **Interpretation limits:** one fixed padded-abc schedule only; no universal SHA-256 injectivity statement, no SHA-256/SHA-256d message/digest collision, no preimage or practical cryptographic attack. Independent mathematical review remains pending.
- **Next research gate:** no automatic sixth/longer-minute attempt. A later attempt needs its own preregistration and a reasoned new solver strategy, encoding or other justified factor. SHA-03 and ARAKR-training locks remain unchanged.
## 2026-12-13 — PR #124 merged; CL-007 five-minute solver evidence integrated on master

- **PR:** [#124 — Research: archive preregistered CL-007 5-minute global solver repeat](https://github.com/NagyLP/ARAKR-RESEARCH/pull/124), CLOSED / MERGED by squash.
- **Merge commit / master HEAD:** 0151f55c979198f5098db796d43a0dcebf289d7f. PR base was d803b318eacd10134ba70c096198509c62f7df1e; final tested branch head was df39402a926a00df55914618de3e8b97ffc8dbcb.
- **Integrated files:** five-minute preregistration and execution report; Evidence Graph nodes/edges and README; canonical negative-results CSV/README; Validation README; root README; command log; project-state snapshot; branch-scoped Python workflow timeout selector.
- **PR validation — 6/6 SUCCESS:** Research discipline #49154407953; Python #49154407873; CPU #49154407904; CBlockHeader #49154407887; Bitcoin Core v27 reference #49154407949; TupleHash #49154407866. The PR Python run used the standard PR-event 60,000 ms solver timeout; it is not the separately recorded 300,000 ms experiment.
- **Primary five-minute experiment remains:** push run #49152680714, source revision 1ea525d3ffd3a69255bc821737410bd9ebaf7aa8; UNKNOWN / timeout, elapsed 304267.892 ms, timeout_ms=300000, complete_domain_query=true; formula SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa; no SAT witness and no UNSAT proof.
- **Artifact integrity:** artifact #16692358980 ZIP SHA-256 2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4; local ZIP digest matched GitHub. Formula member hash also matched JSON/manifest.
- **Post-merge verification at this synchronization:** CPU master run #49154829496 SUCCESS; master Python run #49154829423 still running. A separate push-triggered repeat #49154400895 was also running; it is not substituted for the primary preregistered run.
- **Result classification:** INCONCLUSIVE_SOLVER_QUERY; the archive contains seven inconclusive solver-query records and two bounded NR-01 mathematical counterexamples. CL-007 remains OPEN_NOT_PROVEN.
- **Phase locks:** SHA-03 LOCKED; ARAKR training LOCKED; no agents activated; final architecture acceptance NOT GRANTED.

## 2026-12-14 — CL-007 fixed-target residual and 2-adic method development

- **Authorization:** Kapitány authorized continuation of CL-007 mathematical work on 2026-12-14.
- **Branch:** research/cl007-2adic-residual-r1, isolated from master.
- **Preregistration:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214 committed before the solver implementation and experiment workflow.
- **Fixed-target question:** one padded-abc schedule; C0=C3(H0) for a frozen H0; find another preimage by solving the exact G3 residual over three free 32-bit words (96 symbolic bits), excluding the known tuple. No T3 collision-pair condition is imposed.
- **Mathematical basis:** the existing r=3 elimination reconstruction exactly satisfies output coordinates 3..7; the new solver constrains only coordinates 0..2. Symbolic reconstruction must match the existing Python reconstruction and residual map before solver execution.
- **2-adic method:** a scalar congruence solver and a kernel-cardinality helper for an already supplied Smith-diagonal system were added. General matrix Smith reduction, nonlinear SHA lifting and any solver-driven domain pruning remain unimplemented.
- **Validation and execution:** tests and one marker-gated 60-second query are defined on the branch. At this command-log entry, no CI execution has been observed and no SAT, UNSAT or UNKNOWN solver result is claimed.
- **Interpretation guard:** UNKNOWN is inconclusive; UNSAT is scoped to the one target and schedule; SAT requires three separate exact forward checks. No change is made to CL-031 or the full CL-007 scientific status.

## 2026-12-14 — One preregistered CL-007 r=3 fixed-target query trigger

- **Experiment ID:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214.
- **Frozen model:** one padded-abc schedule; target C0=C3(H0) from the preregistered known state; exact r=3 elimination reconstruction; three free 32-bit words (96 symbolic bits); known free tuple excluded.
- **Execution guard:** .github/workflows/cl007-r3-fixed-target-residual.yml runs only on this branch when the commit message starts with [ARAKR-CL007-R3-FIXED-TARGET-60S]. Timeout is exactly 60,000 ms.
- **Pre-execution controls:** scalar 2-adic congruence tests; symbolic reconstruction vs Python elimination; reduced residual vs first three exact output discrepancies; fixed-target known-root check; three independent SAT witness forward checks.
- **Expected evidence:** exact SMT-LIB, JSON result and manifest in the named GitHub Actions artifact.
- **Scientific status before execution:** NOT_YET_EXECUTED. No SAT, UNSAT or UNKNOWN result is asserted in this entry.

## 2026-12-14 — CL-007 fixed-target r=3 residual query result archived

- **Experiment:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214.
- **Preregistration:** 05_VALIDATION/CL007_R3_FIXED_TARGET_RESIDUAL_PREREGISTRATION_R1.md.
- **Execution:** GitHub Actions #49190652514, source revision 77c7e55f7300556355643c221d5d96bd835c2dac.
- **Preflight:** 12/12 tests PASS.
- **Solver:** Z3 5.5.0, configured timeout 60,000 ms; elapsed 60,004.999 ms; status UNKNOWN; reason_unknown=timeout; 96 symbolic bits; formula SHA-256 e14c0bace95fbee2b2c1f5e476f0199f163da8d40abd1be3e99f456d9438a67d.
- **Artifact:** #16708206428; GitHub ZIP digest sha256:62835994f2d1776ae6bff9062af62dee70dfb115295efd1ffe2ba85fb693d779; downloaded and locally recomputed digest matched. Exact formula, result JSON and manifest archived.
- **Disposition:** canonical negative-results register entry CL007-R3-FIXED-TARGET-RESIDUAL-20261214 recorded as INCONCLUSIVE_SOLVER_QUERY. No alternate preimage, no UNSAT proof, no general r=3 injectivity conclusion.
- **Status:** CL-031 remains OPEN; CL-007 remains OPEN_NOT_PROVEN. Any new solver encoding requires its own preregistration and independent exactness checks.

## 2026-12-14 — Authorized SHA-256d graph model R1

- **Authorization:** Kapitány authorized the initial graph model and related mathematical work on 2026-12-14.
- **Base:** master 051623a79ebb3a6621a03c86d1e79a69c7aa8318; isolated branch research/sha256d-graph-model-r1.
- **Preregistration:** ARAKR-SHA256D-GRAPH-MODEL-20261214, committed before model implementation.
- **Model:** hierarchical operation-level DAG covering independent inner/outer padding, block chaining, 64-word schedules, 64 round nodes per block, feed-forward, digest serialization and inner-to-outer dependency.
- **Tensor layer:** local Boolean indicator-factor specifications for XOR, AND, NOT, Ch, Maj and full adder. Full bit-level graph expansion and contraction are explicitly out of scope for R1.
- **Genesis target:** 80-byte serialized header; expected two inner compression blocks and one outer block; expected 3 compression modules and 192 round nodes; raw digest cross-checked against hashlib and archived Core value by tests.
- **Implementation and tests:** files added to branch; CI execution and external review are pending. No test pass is claimed yet.
