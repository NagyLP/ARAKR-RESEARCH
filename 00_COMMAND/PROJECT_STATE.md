# ARAKR Project State

**Snapshot date:** 2026-12-13 (Europe/Budapest)  
**Governance baseline:** MASTER-R1, 2026-12-04  
**Project lead:** Kapitány  
**Execution role:** Elsőtiszt

## Repository

- Repository: https://github.com/NagyLP/ARAKR-RESEARCH
- Visibility: PUBLIC, explicitly retained by the Kapitány for multi-agent discoverability.
- Default branch: `master`
- Current master/documentation snapshot before the five-minute solver experiment: `d803b318eacd10134ba70c096198509c62f7df1e` (PR #123 documentation synchronization after PR #122). The separate CL-007 five-minute experiment is on research/cl007-64r-global-5min-20261213 and is not yet a master commit.
- Last source-bearing revision: `fba7bb38c50394d6760ba5377a8fc0558107deca` (PR #114; global fixed-schedule 64-round solver, runner, tests and preregistration). PR #122's PR-head CI: Python [#49150532072](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532072), CPU [#49150532102](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532102), Research discipline [#49150532040](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532040), SHA-02 Core [#49150532100](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532100), CBlockHeader [#49150532047](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532047) and TupleHash [#49150532084](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532084) all SUCCESS.
- GitHub connector read/write permission: confirmed.
- Local native `git ls-remote` from the assistant's execution container: BLOCKED by DNS resolution failure. GitHub API file reads/writes and GitHub Actions checkout have been successful. Do not describe the local runtime as having completed a native `git pull`.

## Merged project work

| PR | Workstream | Merge commit | Status |
|---|---|---|---|
| #1 | MASTER-R1 bootstrap, governance, directory indexes, GI source transcription | `e2fb0ee567d07c4bfd6436922bd96b75d0f8201b` | MERGED |
| #2 | GI dimensional and conditional stability audit, synthetic recurrence probe | `10a774d28fd87f4dde929a56b9ed0d1cac22af72` | MERGED |
| #3 | SHAKE256 / TupleHash256 reference, NIST test vectors, CI workflow | `ebebdcff01482f3707410f04fdd2070b3fb86692` | MERGED |
| #6 | Status synchronization, test provenance, review queue | `c7793ce4eb0bf7e40ef847ae065e93ac242a66c4` | MERGED |
| #8 | SHA-02 Genesis Python reference and seven tests | `43377657ca40c621421c562f82166197dc583851` | MERGED |
| #9 | SHA-02 native C++ harness, source audit, execution report, Copilot profiles | `21c8e1eede078cef8a4ba66d478b0d26a552ffbf` | MERGED |
| #10 | Post-PR9 project status and agent-profile synchronization | `e0c0e3e2762559223c242e4d676d239f86309b8f` | MERGED |
| #11 | Full CBlockHeader integration harness and test design | `c457c79b2d0a4bf0e807bc6a24b400c4a50a9ed5` | MERGED |
| #12 | SHA-02 full-header integration job enabled in active CI | `265604a3b9a8ca1550179ef069c9339001db9dd2` | MERGED |
| #27 | GI state-space closure and dimensional consistency audit R1 | `96b7361572f1b7572bb1cbd237d51b9da3e1d202` | MERGED |
| #28 | GI source reconciliation and conditional I-branch exponential lower bound | `ef6c11628f2ef583d3a06c94504dd95e1499658c` | MERGED (owner merge) |
| #29 | CI check-name disambiguation and Ruleset profile | `c6c9fd58f800ce6713b5cf6c2125728eefe6116d` | MERGED |
| #30 | Identify ChatGPT Codex Connector bypass and document remediation | `e103a0dcc7004cc4ec594506b8cb3fa797b71f54` | MERGED |
| #32 | Canonical SHA-02 192-round JSONL trace and archive integrity checks | `7b3677a5314dafb5259a7adc2746647b12f333b7` | MERGED |
| #33 | UPN source reconciliation for M4/H9 semantics and same-step recurrence notation | `0ac63e6d0dbdf3377cceb318b2806ee72e9cbded` | MERGED (owner merge) |
| #34 | H9 operational-state clarification in GI audit | `7f3ff0d2e7ed9c3d91c3875cc0ed8153b560b969` | MERGED |
| #36 | Conditional exponential I-branch recurrence probe and regression tests | `f2e4918a9d59a8e2ac443bc4961064fd4f8ec23b` | MERGED (owner merge) |
| #37 | Record executed CI evidence for GI I-branch regression tests | `d963f7b03c983bbc61f5bc52efcab2dac029657c` | MERGED |
| #42 | Exact I-branch recurrence solution, induction proof, and beta-boundary tests | `06d48503296fdae3f3514f3bf3c386c965c8a799` | MERGED |
| #45 | SHA-02 native Bitcoin Core SetCompact / CheckProofOfWork runtime integration | `2fd6d2ae16185b2aca62655596608880c3d3a604` | MERGED |
| #58 | Documentation synchronization after CPU timing analyzer hardening | `b404cd59812246f8159900668a76063a59162151` | MERGED |
| #59 | Restore long-horizon research roadmap and synchronize proposal indexes | `8a251e393253bba616de40652e75af2cdcc4372a` | MERGED |
| #60 | Initial SHA-02 Core C1 midstate scaffold (corrected by PR #61) | `8a1e1dea6349fe097aa23df12d3112cfac385138` | MERGED / SUPERSEDED BY #61 |
| #61 | Native Core C1 midstate verification and SHA-02 audit/status correction | `7a5d7df7f710898b56000cf084efbde30723f9c1` | MERGED |
| #62 | Post-SHA-02 documentation synchronization | `bdd67a06abc6be87acfc8daa83dcbba032637a4d` | MERGED |
| #63 | Extended field-theory specification and scalar-tensor probe | `df82cd39c1e0ac61adbd4553e864e0855f95ee7d` | MERGED / PROPOSED RESEARCH ONLY |
| #64 | ISR01 fixed-round inverse proof, tests, claim register and trace schema | `0b9b1568f9bc7fd046d40489c0a2609b61bf4468` | MERGED BY REPOSITORY OWNER |
| #66 | Pin Python CI dependencies; execute pytest-style scalar-tensor tests; generate ISR01 artifact | `2e64901f185bb6ea024f10278e1ed5dd15c5d7cb` | MERGED BY REPOSITORY OWNER; PYTHON CHECK FAILS ON KNOWN ISSUE #67 |
| #68 | Record PR #66 merge, master CI failure and FIPS 180-4 normative-reference status | `0d6c9a84d3db949f07f7934fcaea9779b6711f3a` | MERGED (REBASE); DOCUMENTATION ONLY |
| #84 | CL-007 multi-round structural theorems T1–T5 and standard-library probe | `cff665cf32c57f61736c2f627c24cfedfb41f14c` | MERGED |
| #85 | Extend ISR01 claim register with CL-026..CL-031 | `a7333f2f7bd32834449cc8a9ae4f42adf19ac84d` | MERGED |
| #86 | Document CL-007 multi-round structural theorems | `e3a9d1142347355714b46f9b894183aec5fc0737` | MERGED |
| #87 | Add CL-007 T1–T5 regression tests | `9a8ed5c868b57f7044766c6738d5bb209dc1a6a4` | MERGED |
| #88 | Consolidate multi-round probe, tests and structural record | `d5022b56705e960b123bbdc132376e19c1d1e386` | MERGED |
| #89 | Synchronize SHA-256 compression structure README | `a1ac9bc4a80b26d393ce0bd4cd06fb3cb8ef2c7c` | MERGED |
| #90 | Explicit CL-007 r=1,2,3 elimination reconstruction/residual maps, full-output tests, claim-register extension and research negative-results archive | `2dd4e2d1e48432319f76b8a34139cc4b305d5bfe` | MERGED BY REPOSITORY OWNER |
| #91 | Post-PR #90 project-state and validation-document synchronization | `091eadf9ed0450b35837b918e19c753963c09df6` | MERGED (SQUASH) |
| #92 | Add 10,000-iteration-per-depth CL-007 elimination stress audit to Python CI; CL-040 | `40c30a901a177448a9b78e2db9503090055baa8c` | MERGED (SQUASH) |
| #93 | Post-PR #92 README, validation and evidence synchronization | `8b60a7c7e2639e966c4e19a30b6efc6dc62adc89` | MERGED BY REPOSITORY OWNER |
| #94 | General reconstruction and identifiability analyzer R1 specification; proposal-only | `836fff1809b14b3f17e6345964ac426d68b86f09` | MERGED BY REPOSITORY OWNER; PROPOSED ONLY |
| #95 | Post-PR #94 master status synchronization and CI evidence | `b97d40a563cde27a4633c0679fc507d0765bb321` | MERGED (SQUASH) |
| #96 | Root README synchronization after PR #95 | `1c7576f7b81e6cab974d50cbaa64f9b87553cb9c` | MERGED (SQUASH) |
| #97 | Exact exhaustive finite-state preimage-fiber reference backend, Z3xZ3 model and 13 tests | `39d64349b8908f541fa2722efe681e308b56b48e` | MERGED (SQUASH) |
| #98 | Record finite-fiber PR/master CI evidence and roadmap update | `d8a2edf4d56d87c38c43658b47267385e8652d3c` | MERGED (SQUASH) |
| #99 | Mandatory negative-results rule and Z3 finite-integer toy adapter | `4f7f2e9e8ed2adf628fcd26d21867abea60f4213` | MERGED; CI DEPENDENCY FAILURE RECORDED |
| #100 | Pin Z3 dependency, execute solver demo in CI, synchronize rule and adapter documentation | `0b4f6bdc129f71ac23aa05570b72eed33ba77130` | MERGED; PR AND MASTER CI PASS |
| #101 | Synchronize mandatory negative-results rule and Z3 solver-equivalence evidence | `624daaa934e04fd6dcfddabd9deb1fcdf84f9060` | MERGED (SQUASH) |
| #102 | Exact CL-007 32-bit BitVec forward model, tests and CI demo | `863bbe47a2b6651a4136a01d15f48dde5461f1b7` | MERGED; PR/MASTER CI PASS |
| #103 | Record CL-007 BitVec PR and master validation evidence | `e311899e13a2d9c2cc8234a02bf42f0eea0146fb` | MERGED |
| #104 | CL-007 Boolean differential and bidirectional search engines | `6a860adf36af35b27a53adeea77b1b0a10296577` | MERGED; PR/master CI PASS |
| #105 | Post-PR #104 merge-state documentation synchronization | `2602d362fe20e23ce280e2bbccd69a78c7f04ae6` | MERGED |
| #106 | Archive post-merge CL-007 master witness and artifact verification | `fbc742ae1221d38ef6884c1e68219ab39ac4ab68` | MERGED; PR/master CI PASS |
| #107 | Clarify Bitcoin ECDLP two-sided search/MITM limits; synchronize CL-007 master evidence | `05a03e30e725105a004455b7eda314a08effef91` | MERGED; documentation only |
| #109 | Normalize CL-007 T3 collision-difference sign convention (`Delta = H2 - H1`) | `841a6e8cda7b53cd9124cbfa03a4710252d2c49a` | MERGED; PR/master CI PASS |
| #110 | Synchronize project state, README and CL-007 final master evidence | `86de7e20cd5323a086f5aa6daa9d2471b33f4968` | MERGED; 5/5 PR CI + post-merge master Python/CPU CI PASS; documentation only |
| #111 | Record PR #110 master HEAD and tested-source baseline separately | `195770f54d53203fc32765becdd97d612eb0b0c6` | MERGED; PR 5/5 CI PASS; master Python/CPU PASS |
| #112 | Preregister and execute bounded r=3 T3-constrained collision search; internal T1–T5 re-derivation | `9f0418146d72d7f92c582b21d6cd8f5152e607fc` | MERGED; r=3 UNKNOWN/timeout in PR and master runs |
| #114 | Complete fixed-schedule 64-round global two-state query: solver module, runner, tests, preregistration and CI artifact | `fba7bb38c50394d6760ba5377a8fc0558107deca` | MERGED; PR checks PASS; post-merge Python/CPU CI PASS; 64-round result UNKNOWN/timeout, archived |
| #115 | Record PR #114 CL-007 64-round query outcome, execution report and archive integrity | `3fd59f6940c1ee1a4be47fd7a9f9963e883e8a9a` | MERGED; 5/5 PR CI PASS; documentation only |
| #116 | Reconcile CL-007 r=3 and 64-round query results with PR #115 master | `ce0a7f789d7ae6e3d106902fe176abbdaeb28634` | MERGED; documentation only; r=3/64r result matrix integrated |
| #117 | Supplemental PR115 evidence synchronization | — | CLOSED WITHOUT MERGE; diverged branch not integrated as a unit; content reconciled selectively in later documentation |
| #118 | Record PR115 post-merge CL-007 r3/64r master rerun and artifacts | `d75391906a11ea7a607f6fb690bbd10a53ca7436` | MERGED; 8 files changed; documentation-only; post-merge Python/CPU CI PASS |
| #119 | Audit master ancestry, merge/rebase constraints and research-evidence state | `c376b6f327420306e6da6c3c1db6851db32f7eeb` | MERGED; documentation/audit baseline; no source or phase-lock change |
| #120 | Add research-discipline standard, PR template, linear-history/base validator, tests and inconclusive-result register reconciliation | `f52f8aaaadf347accbe53578a5ba5ebe491761db` | MERGED; PR discipline check and post-merge Python/CPU CI PASS; host ruleset enforcement still needs administrator action |
| #122 | Mandatory evidence-continuity research lifecycle, process mathematics, preregistration/test gates, central evidence graph, CL-022/024 NR-01 entries and CI validators | `c7a65a60cdbafb72116694f86528eacc3d28a3e9` | MERGED; 6/6 PR workflows SUCCESS; post-merge Python/CPU queued at this snapshot |
| #123 | Synchronize master README, command log and project-state after PR #122 | `d803b318eacd10134ba70c096198509c62f7df1e` | MERGED; documentation/state snapshot synchronization |
| #124 | Archive preregistered CL-007 complete 64-round two-state solver repeat with 300,000 ms timeout; execution report, INCONCLUSIVE register entry, Evidence Graph and documentation | `0151f55c979198f5098db796d43a0dcebf289d7f` | MERGED; 6/6 PR workflows SUCCESS; post-merge master Python #49154829423 and CPU #49154829496 both SUCCESS |

## Current research status

| Workstream | Status |
|---|---|
| SHA-02 Bitcoin Core v27.0 source audit | PINNED source traced at exact commit; source report prepared |
| SHA-02 Python reference | EXECUTED; 7/7 tests passed locally and in GitHub Actions |
| SHA-02 native C++ CSHA256 harness | EXECUTED; compile and run SUCCESS in GitHub Actions |
| SHA-02 full CBlockHeader::GetHash integration | EXECUTED / PASS in Actions; actual CBlockHeader + Serialize/VectorWriter + HashWriter + CSHA256 path verified |
| SHA-02 C1 from native Core internal state | EXECUTED / PASS; pinned Core `CSHA256` internal state matches MASTER-R1 C1 (dedicated CI run #14) |
| SHA-02 192-round archive | EXECUTED / ARCHIVED; deterministic CSV and compressed record committed; Issue #13 completed |
| SHA-02 independent source/implementation review | OPEN / UNASSIGNED (Issue #7) |
| ISR01 single SHA-256 round inversion | DERIVATION SPECIFIED; 9 local tests PASS; independent proof review pending |
| ISR01 fixed 64-round working-state schedule | COMPOSITION OF BIJECTIONS; bidirectional tests PASS; independent proof review pending |
| SHA-256 compression bijectivity in initial chaining state | OPEN / NOT PROVEN (CL-007); feed-forward operand depends on the initial state |
| CL-007 exact 32-bit BitVec forward model | IMPLEMENTED; post-PR #120 master push CI PASS (174/174 unittest tests); forward-equivalence checks r=1,2,3,64 and known-pair checks r=1,2 PASS; elimination stress 10,000 reconstructions, 10,000 eliminated-tail and 20,000 residual checks at each r=1,2,3 PASS; pytest groups 47/14/12/6 PASS; independent review pending |
| CL-007 differential / bidirectional engine | IMPLEMENTED; post-PR #120 master run #49142546438 reproduced bounded free-start fixed padded-abc r=1/r=2 collision witnesses (34.889 ms / 4,775.982 ms), each passing the separate Python-round implementation and Z3 BitVec forward checks; four fixed-target direct/bidirectional controls UNKNOWN at ~10 s; r=3 T3 query UNKNOWN/timeout at 60,012.367 ms. Independent mathematical review pending |
| CL-007 global 64-round two-state query | IMPLEMENTED / EXECUTED; post-PR #120 master run #49142546438 returned UNKNOWN/timeout at 64,552.081 ms with `complete_domain_query=true` for the complete 512-bit two-state domain of one fixed full padded-abc schedule; formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`; injectivity remains OPEN / NOT PROVEN |
| Bitcoin ECDLP two-sided-search boundary | DOCUMENTED / ANALYSIS ONLY; generic 256-bit prime-order ECDLP remains ~2^128 group operations; BSGS has ~2^128 storage, Pollard rho low memory; no private-key recovery implementation or result |
| Finite-state preimage-fiber + Z3 toy solver adapter | IMPLEMENTED; PR/master CI PASS, 138/138 tests; exact complete fibers for four observations match exhaustive reference; independent review pending |
| ISR01-1.0 trace bundle | IMPLEMENTED; 4 local tests PASS; Actions run #47929012416 generated and uploaded 192-record ISR01 artifact; PR #66 explicitly runs pytest-style scalar tests |
| Scalar-tensor numerical probe / EFT reduced ODE | CORRECTED through PR #73 under declared (-+++) convention and dimensional normalization; scalar-tensor pytest group 47/47 PASS in post-PR #120 master run; `legacy_r1` runaway retained for audit; model remains a homogeneous 0+1 ODE, not a spatial SPDE; Issue #67 CLOSED. Full EFT field-equation/noise/spatial-extension review remains separate and open |
| Original GI recurrence transcription | RECORDED from MASTER-R1 |
| GI dimensional analysis | PRELIMINARY / CONDITIONAL |
| GI full-system stability | NOT PROVEN |
| GI synthetic recurrence probes | 5 tests passed; not independent verification |
| SHAKE256 / TupleHash256 Python reference | IMPLEMENTED as research/test code |
| Crypto known-answer validation | 10 tests passed locally and in GitHub Actions |
| AI model-weight integrity fingerprint | DESIGN ONLY; canonicalization requirements documented; schema/parser/checkpoint fingerprint/signature not implemented |
| AI-generated public cryptographic parameters | RESEARCH DIRECTION ONLY; no fixed candidate set or independent cryptanalysis |
| Direct oscillator / PLL phase-noise research | HYPOTHESIS ONLY; no calibrated physical measurement |
| GI-WIDEPIPE-1024 | HYPOTHESIS / NOT SPECIFIED |
| GI-ULTRAPIPE | LONG-TERM CONCEPT / NOT SPECIFIED |
| Integrated AI–GI–CRYPTO architecture | PROPOSED; no versioned interfaces or end-to-end implementation |
| CPU timing probe / descriptive analysis | IMPLEMENTED and smoke-tested; no target-hardware campaign or entropy assessment |
| Independent external reviews | REQUESTED; Issues #4, #5 and #7 remain unassigned |

## SHA-02 native execution evidence

GitHub Actions run [#47559633992](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559633992) completed successfully for the Core CSHA256 primitive harness. The subsequent full-header integration runs [#47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243) and [#47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249) also completed successfully.

- Bitcoin Core checkout was verified against `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.
- Core `src/crypto/sha256.cpp` was compiled into a C++ harness with `DISABLE_OPTIMIZED_SHA256`.
- `SHA256AutoDetect()` invoked Core's internal SHA-256 self-test.
- Native C++ output matched C2, C3 and the displayed Genesis hash.
- Four-piece chunked `Write()` produced the same first digest as one-shot input.
- Runner: Linux x86_64, kernel `7.0.0-1020-azure`.
- Compiler: GCC 15.2.0.
- Python reference job: Python 3.14.4, 7 tests passed.
- Native C++ output ended with `RESULT=PASS`.

Full-header integration result: the actual `CBlockHeader` object was serialized with Core `VectorWriter` / `Serialize()`, compared byte-for-byte against the 80-byte Genesis header, then passed through the pinned `CBlockHeader::GetHash()` implementation, `HashWriter`, and Core `CSHA256`. Output: `serialized_header_bytes=80`, raw C3 and displayed Genesis hash matched, `RESULT=PASS`. Remaining limits: no full Bitcoin Core node build is claimed; the deterministic 192-round trace is archived separately and is not the historical R8 record; independent third-party source review remains open.

## Crypto implementation correction

The first uploaded Python Keccak revision contained an incorrect 16th round constant. This was detected by reading back the file and comparing it with the local source.

- Corrected source commit: `d69b94b93f132eb40b96e6cd193c20e190e566ad`
- Correct constant: `0x8000000000008003`
- Incorrect earlier value: `0x8000000080008003`

The corrected source and tests passed the NIST SHAKE/TupleHash checks. The correction history is preserved in the crypto test report.

## GitHub Actions evidence

- Crypto workflow run [#47558215188](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558215188): 10 crypto tests passed.
- Integrated master workflow run [#47558329217](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558329217): 15 tests passed (10 crypto + 5 GI synthetic).
- SHA-02 workflow run [#47559516998](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559516998): native C++ and Python jobs succeeded.
- SHA-02 detailed toolchain run [#47559633992](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559633992): native C++ and Python jobs succeeded.
- Full CBlockHeader integration [#47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243): actual header integration job SUCCESS.
- Combined SHA-02 run [#47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249): primitive C++, full-header C++, and 7-test Python reference jobs all SUCCESS.
- Integrated Python suite [#47560825167](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825167): 22 tests passed.
- These are EXECUTED_TEST results, not independent third-party verification.

## Parallel agent preparation

Prepared GitHub Copilot custom profile files under `.github/agents/`:

- `sha02-source-auditor`
- `crypto-independent-verifier`
- `gi-dynamics-mathematician`
- `research-archive-auditor`

Index: `08_AGENTS/COPILOT_AGENT_PROFILES.md`.

These profile definitions were merged into `master` via PR #9 and should now be selectable in GitHub Copilot's issue assignment dialog. The GitHub API assignment attempt on Issue #7 did not persist; a subsequent issue read showed no assignee. No Copilot session is currently verified active. The Kapitány can activate them using the issue Assignees UI, selecting Copilot and then the intended custom profile, subject to Copilot plan and repository policy.

Open review packets:
- Issue #4: independent Keccak/SHAKE256/TupleHash review.
- Issue #5: independent GI mathematical review.
- Issue #7: SHA-02 Bitcoin Core v27 source audit.

## Phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent activation: no additional agent sessions verified active; profile activation is subject to Kapitány authorization.
- Final architecture: NOT ACCEPTED; acceptance reserved to Kapitány.

## ISR01 evidence update — 2026-12-07

- Branch: `research/isr01-round-inversion-trace-r1`, created from master `df82cd39c1e0ac61adbd4553e864e0855f95ee7d`.
- Added `ROUND_INVERSION_PROOF.md`, `TRACE_FORMAT.md`, and `ISR01_CLAIM_REGISTER.csv` under `02_CRYPTOGRAPHY/SHA256d/`.
- Added Python fixed-round forward/inverse and fixed-schedule code; 9 local tests passed, including 2,048 deterministic random single-round states, both inverse identities, SHA-256 known-answer examples, padding boundaries and Genesis references.
- Added ISR01-1.0 generator/validator; 4 local tests passed. It recomputes the Genesis input, message schedule, K, T1/T2, state transitions, feed-forward and integrity checks.
- CL-007 remains OPEN_NOT_PROVEN. The proof does not establish compression bijectivity in the initial chaining value.
- The 192-round legacy CSV/JSONL trace is preserved; it is not historical R8 recovery or a full Core internal-state dump.
- GitHub Actions validation and independent mathematical review remain pending. No master merge or governance-lock change is performed by this branch.

## Next work

1. Recover or reconstruct the 192-round record only from authoritative evidence and an explicit instrumentation protocol.
2. Activate the specialist Copilot profiles through GitHub issue assignment, if the Kapitány authorizes their use and the plan/repository settings permit it.
3. Obtain independent review results for issues #4, #5 and #7.
4. Recover the authoritative `gamma(t)` definition and `H9` meaning.
5. Close GI state/time/unit definitions before deriving a full Jacobian.
6. Define canonical GI-state serialization before finalizing digest schema.


## Post-PR10 / PR11 status

- PR #10 status synchronization merged at `e0c0e3e2762559223c242e4d676d239f86309b8f`.
- PR #11 full-header harness/test-design merged at `c457c79b2d0a4bf0e807bc6a24b400c4a50a9ed5`.
- PR #12 (workflow integration job) merged at `265604a3b9a8ca1550179ef069c9339001db9` after its Actions checks passed.


## 2026-12-05 21:07 CET — Superseding state snapshot

- Current observed master HEAD: `6334cfdd5896f100ecceb0a2a45b9afd0b5005fd` (PR #19 merge).
- PR #1 bootstrap is already merged. The old `research/bootstrap-r1` branch is 76 commits behind and 0 ahead of master; do not merge it again.
- The SHA-02 192-round deterministic trace, Python generator, tests, metadata, compressed archive and checksums are present. Issue #13 was closed as completed.
- The C++ trace implementation is present and the report records a local cross-implementation PASS. GitHub Actions C++ cross-check job is not yet confirmed passing; the latest observed post-merge run #47563125431 ran only the Python test job.
- Independent review issues #4, #5 and #7 remain open and unassigned. Four Copilot profile definitions exist under `.github/agents/`; no active Copilot session is confirmed.
- No local native Git pull is claimed from the assistant environment. GitHub API branch and file operations are available.
- SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — PR #20 and current automation work

- PR #20 merged into master at `8183e7b3ab05ba788fce4cd0e7daeb65e8161536`.
- The merged update records the 192-round trace as archived and Issue #13 as completed.
- The C++ cross-implementation's local comparison is reported PASS; GitHub Actions C++ cross-check remains unconfirmed. The latest observed run #47563949726 is Python research tests only.
- Follow-on branch `research/merge-automation-r3` is based on the PR #20 merge commit.
- Native auto-merge and master branch protection are not confirmed configured.
- Specialist Copilot profiles exist, but Issues #4, #5 and #7 have no assignees; no Copilot agent session is confirmed active.
- SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — SHA-02 C++ trace CI confirmed

- GitHub Actions run #47564120245 passed all five SHA-02 jobs, including `sha02-192-round-cpp-crosscheck`.
- Job log confirms Python/C++ CSV byte-for-byte equality; both SHA-256 checksums equal `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`.
- Artifact ID `15951490426`; actual retention is 90 days due repository maximum.
- This is cross-implementation execution evidence, not an external cryptographic audit.


## 2026-12-05 — Latest master and repeat validation

- Latest observed master HEAD: `2ea106dd46bc8378abd320a9c87859e4fde878bf`, PR #22 merge.
- PR #21 remains an open documentation/automation PR; its branch is three commits behind master due to the concurrent PR #22 merge. The changed file sets do not overlap.
- PR #21 updated-head validation: SHA-02 workflow #47564294529 SUCCESS (all five jobs), Python research suite #47564294561 SUCCESS, full-header integration #47564294535 SUCCESS.
- The 192-round Python/C++ byte-for-byte comparison has passed in GitHub Actions.
- SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — PR #21 merged

- PR #21 merged to master at `7fa22b3e5661252217fafc02e446b7eb64e37809`.
- The GitHub merge automation policy is documented; auto-merge and branch protection are not yet confirmed enabled.
- SHA-02 cross-implementation CI run #47564294529 passed all five SHA-02 jobs, including the 192-round C++ trace comparison.
- Python research suite #47564294561 and full-header integration #47564294535 passed.
- The C++/Python trace outputs are byte-identical with matching SHA-256 checksum `b2ff531dca58c1aa18213d2d1da4c670b1cb5ba8d4eaea3ffd3627a220ae2c3e`.
- No external independent audit is claimed. SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — PR #24 merged

- PR #24 merged at `b9f94ae87edf6d5b00e971b42898c0267f121239`.
- Added conditional coupled-feedback GI audit with a candidate discrete Luck-state closure and spectral-radius derivation.
- This is not a proof about the original GI model; missing gamma(t), H9, time indexing and units remain unresolved.
- Python suite #47564839060: 29 tests passed.
- SHA-02 workflow #47564838961: all five jobs passed.
- Issue #5 updated with an independent review request; no reviewer/agent is assigned.
- SHA-03 and ARAKR training remain LOCKED.


## 2026-12-05 — Current snapshot after PR #30

- **Observed master HEAD:** `e103a0dcc7004cc4ec594506b8cb3fa797b71f54`.
- **PR #27:** assistant merge; GI state-space/dimensional audit added. CI: Python #47566922775, SHA-02 #47566922760 (5/5), full-header #47566922774 — SUCCESS.
- **PR #28:** repository owner merged source reconciliation and the conditional original I-branch lower-bound audit. CI on PR head: Python #47567296671, SHA-02 #47567296690 (5/5), full-header #47567296628 — SUCCESS.
- **PR #29:** assistant merge; unique PR status-check names and Ruleset policy profile. PR CI: #47567609145, #47567609135 (5/5), #47567609352 — SUCCESS. Post-merge Python #47567663824 — SUCCESS.
- **PR #30:** assistant merge; identified bypass actor 1144995 and documented removal of unconditional bypass. PR CI: #47567804616, #47567804722 (5/5), #47567804614 — SUCCESS. Post-merge Python #47567880987 — SUCCESS.
- **GI audit:** `01_GI_MATHEMATICS/GI_STATE_SPACE_DIMENSION_AUDIT_R1.md` is present in master. The original equations are unchanged; the 4-state forward-Euler closure remains a candidate only. The conditional I-branch bound requires same-step `R_macro(t)`, non-negative E/D inputs, `alpha,delta>=0`, `beta>0`, `eps2>0`, and `I0>0`; positivity of I follows by induction. It is not a full-system stability theorem.
- **Source limitations:** gamma(t) remains format-damaged. H9 has a documented 9w1 stability/harmonization analogy, but no mathematical mapping, units, domain, dependencies or time law. The UPN report and 2026-11-01 reconstruction are partial-source records, not the complete raw original Branch.
- **Independent review:** Issues #4, #5 and #7 remain OPEN / UNASSIGNED. No Copilot agent session is verified active.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED; no agent creation/activation or final architecture acceptance is claimed.

### Ruleset snapshot — ID 28832691 (`Elsőtiszt`)

- Enforcement: ACTIVE; target: `~DEFAULT_BRANCH` (master).
- Current rules array: `non_fast_forward` and `deletion` (force-push and branch-deletion blocks). It still does not require a PR, passing status checks, conversation resolution, or approvals.
- Bypass actor: Integration ID `1144995`, identified as the ChatGPT Codex Connector; `bypass_mode=always`. Removal is recommended and is not yet confirmed.
- Repository `allow_auto_merge=true` is only feature availability; unattended auto-merge is not considered configured or safe without required rules.
- Verified PR check contexts: `python-tests-pull_request`, `python-reference`, `bitcoin-core-cpp`, `sha02-core-cblockheader-integration`, `sha02-192-round-trace`, `sha02-192-round-cpp-crosscheck`, `full-header-cblockheader-integration`.
- `python-tests-push` is the push/post-merge check, not the PR gate.
- No native local `git pull` is claimed; branch/file/PR operations were performed through GitHub integration.


## 2026-12-05 — Current snapshot after PR #34

- **Observed master HEAD:** `7f3ff0d2e7ed9c3d91c3875cc0ed8153b560b969`.
- **PR #32:** merged SHA-02 canonical 192-round JSONL trace, tests, checksum manifest, report update, and stronger archive-verification workflow. Merge commit: `7b3677a5314dafb5259a7adc2746647b12f333b7`.
- **PR #33:** merged by the repository owner. Added UPN GI source reconciliation and updated the dimensional/state-space audit and GI index. Merge commit: `0ac63e6d0dbdf3377cceb318b2806ee72e9cbded`.
- **PR #34:** merged H9 state-space clarification. Merge commit: `7f3ff0d2e7ed9c3d91c3875cc0ed8153b560b969`.
- **PR #32 CI:** Python #47569035748 SUCCESS; SHA-02 #47569035648 all 5 jobs SUCCESS; full-header #47569035647 SUCCESS. Post-merge Python #47569131639 SUCCESS.
- **PR #33 CI:** Python #47569407165 SUCCESS; SHA-02 #47569407324 all 5 jobs SUCCESS; full-header #47569407174 SUCCESS. Post-merge Python #47569420253 SUCCESS.
- **PR #34 CI:** Python #47569437338 SUCCESS; SHA-02 #47569437303 all 5 jobs SUCCESS; full-header #47569437293 SUCCESS. Post-merge Python #47569509712 SUCCESS.
- **SHA-02 JSONL:** `07_ARCHIVE/SHA02_192_ROUND_TRACE_2026-12-05.jsonl`, 192 records, 61,666 bytes, SHA-256 `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`. This is a newly generated Python trace, not historic log recovery or third-party independent verification.
- **Archive integrity CI:** regenerated CSV gzip is byte-compared against the committed base64 archive, decompressed and compared to regenerated CSV; JSONL is regenerated, count/size/checksum checked, and byte-compared to committed JSONL.
- **GI source correction:** UPN Section 4.5 describes M4 as a 4w5 creativity/whimsy analogy and H9 as a 9w1 stability/harmonization analogy. Neither mapping is numerically operationalized. The complete gamma(t) remains format-damaged.
- **GI recurrence source:** UPN Section 4.6 explicitly writes Luck(t) and R_macro(t) as current-step E/I/D inputs. The UPN report is a partial forensic reconstruction, not the complete raw Branch export.
- **H9 state-space:** H9 is semantically described but its mathematical scalar/function mapping, units, range, dependencies and time law remain missing.
- **Conditional I-branch result:** supported by same-step UPN recurrence notation under the stated non-negative state/coefficient assumptions; still not a full-system Jacobian/stability theorem.
- **Old PRs #15, #17 and #26:** CLOSED / SUPERSEDED, not merged. Unique JSONL trace content and CSV archive verification were transferred into current-master PR #32; the original profiles/source files were already present in master.
- **Independent review:** Issues #4, #5 and #7 remain OPEN / UNASSIGNED. No Copilot session is confirmed active.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED; no additional agents created or activated.

### Ruleset snapshot — ID 28832691 (`Elsőtiszt`)

- Enforcement: ACTIVE; target: `~DEFAULT_BRANCH` (master).
- Latest API rules: `non_fast_forward` and `deletion` — force push and branch deletion are blocked.
- No PR-required rule, required status-check rule, conversation-resolution rule, or approval rule is present.
- Bypass actor: Integration ID `1144995` / ChatGPT Codex Connector; `bypass_mode=always`. Removal remains recommended and is not confirmed.
- Repository `allow_auto_merge=true` enables the Auto-merge feature, but does not automatically enable Auto-merge on each PR.
- Per-PR Auto-merge was attempted on PR #32 after all conditions were already clean; GitHub rejected it with `Pull request is in clean status`. PR #32 was then merged by an explicit merge-commit action after all seven checks passed.
- Required PR check contexts have been verified by successful PR runs: `python-tests-pull_request`, `python-reference`, `bitcoin-core-cpp`, `sha02-core-cblockheader-integration`, `sha02-192-round-trace`, `sha02-192-round-cpp-crosscheck`, `full-header-cblockheader-integration`.
- `python-tests-push` is the post-push/post-merge check, not a required PR check.
- No native local `git pull` is claimed; repository operations were performed through the GitHub integration.


## 2026-12-05 — Current snapshot after PR #37

- **Observed master HEAD:** `d963f7b03c983bbc61f5bc52efcab2dac029657c`.
- **PR #36:** added `iterate_i_macro_feedback` and three regression tests for the conditional original I-branch exponential lower bound. Merge commit: `f2e4918a9d59a8e2ac443bc4961064fd4f8ec23b` (repository owner merge).
- **PR #37:** recorded execution evidence for the new GI regression tests. Merge commit: `d963f7b03c983bbc61f5bc52efcab2dac029657c`.
- **PR #36 Python CI:** run #47570208590, 41 tests, SUCCESS.
- **PR #36 SHA-02 CI:** run #47570208605, all five jobs SUCCESS.
- **PR #36 full-header CI:** run #47570208617, SUCCESS.
- **PR #36 post-merge Python CI:** run #47570230213, 41 tests, SUCCESS.
- **PR #37 Python CI:** run #47570353975, SUCCESS.
- **PR #37 SHA-02 CI:** run #47570353933, all five jobs SUCCESS.
- **PR #37 full-header CI:** run #47570353950, SUCCESS.
- **PR #37 post-merge Python CI:** run #47570396789, SUCCESS.
- **New GI test coverage:** three tests verify the conditional I lower bound across multiple non-negative input/parameter sets, equality when E and D inputs are zero, and input-length validation.
- **Mathematical boundary:** the result remains conditional on same-step \(R_{macro}(t)\), non-negative E/D, \(\alpha,\delta\ge0\), \(\beta>0\), \(\epsilon_2>0\), and \(I_0>0\); I positivity follows by induction. The tests do not establish that real data always satisfy those assumptions and are not an independent mathematical review.
- **GI unresolved:** H9 is semantically described as a 9w1 stability/harmonization analogy, but no operational scalar/function, unit, domain, dependency or time law exists in the source material. M4 is a 4w5 creativity/whimsy analogy, also uncalibrated. Full \(\gamma(t)\) remains format-damaged.
- **Independent review:** Issue #5 remains OPEN / UNASSIGNED; no Copilot agent session is verified active.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.



## 2026-12-05 — Current snapshot after PR #42

- **Observed master HEAD:** `06d48503296fdae3f3514f3bf3c386c965c8a799`.
- **PR #42:** merged exact non-autonomous I-branch solution, proof by induction, and beta-boundary tests. Merge commit: `06d48503296fdae3f3514f3bf3c386c965c8a799`.
- **Exact I solution:** for \(q=1+\epsilon_2\beta\), \(g_t=\alpha E_t+\delta D_t\), the current-step recurrence has \(I_t=q^tI_0+\epsilon_2\sum_{k=0}^{t-1}q^{t-1-k}g_k\).
- **Sufficient lower-bound domain:** E/D non-negative, alpha/delta non-negative, beta/epsilon2 positive, and I0 positive. I positivity is a consequence of the recurrence, not a separate assumption.
- **Boundary interpretation:** beta=0 removes self-amplifying geometric feedback; beta<0 with \(0<q<1\) contracts the I self-feedback absent external forcing. Non-zero external forcing can change the total trajectory.
- **PR #42 Python CI:** #47571097659 SUCCESS, 44 tests, OK.
- **PR #42 SHA-02 CI:** #47571097698, all five jobs SUCCESS.
- **PR #42 full-header CI:** #47571097743 SUCCESS.
- **Post-merge master Python:** #47571182193 SUCCESS, 44 tests, OK.
- **GI DYN-003:** EXECUTED_TEST / CI_PASS. This is synthetic regression evidence, not empirical validation or independent mathematical review.
- **Independent review:** Issue #5 remains OPEN / UNASSIGNED.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED.


## 2026-12-07 — Current verified repository snapshot

- **Observed master HEAD:** `7abafab2525dec9873071928687a59370c2f0a86`.
- **PRs #50, #51, #52 and #53:** all observed MERGED. PR #53 merged CPU timing instrumentation, Linux/GCC and Windows/MSVC smoke workflows, corrected source classification, APERF/MPERF guidance, and the separate AI-generated public-parameter workstream.
- **Post-merge Actions:** Python research suite run [#47579690397](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47579690397) SUCCESS; CPU timing probe run [#47579690386](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47579690386) SUCCESS, including Linux/GCC smoke and Windows/MSVC compile/CLI smoke.
- **Open PRs at the time of this snapshot:** none.
- **Independent review queue:** Issues #4 (Keccak/TupleHash), #5 (GI mathematics), and #7 (SHA-02) remain OPEN / UNASSIGNED. Existing Copilot profile authorization is not proof of an active session; no reviewer session or completed external audit is claimed.
- **Current development branch:** `research/cpu-timing-analysis-r1`, created from the observed master HEAD above.
- **New development:** `05_VALIDATION/analyze_cpu_timing_probe.py` adds descriptive sample statistics, lag-1 adjacent-sample correlation, AUX diagnostics, source-file SHA-256 checksums and JSON reporting. `05_VALIDATION/test_analyze_cpu_timing_probe.py` adds seven targeted tests. Seven tests passed locally in the development environment; branch CI is pending.
- **Workflow extension:** `.github/workflows/cpu-timing-probe-smoke.yml` now runs the analyzer and includes its JSON report in the smoke artifact. This extension is on the development branch, not yet part of master.
- **No new hardware result:** no measurement from the Kapitány's own PC has been collected. Existing smoke samples are software/build evidence only.
- **Interpretation boundary:** the new analyzer is descriptive. It is not a randomness test, min-entropy estimator, SP 800-90B assessment, RNG, conditioner, DRBG or cryptographic key generator.
- **Phase locks:** SHA-03 and ARAKR training remain LOCKED; final architecture remains NOT ACCEPTED. Existing scoped Copilot authorization and the prohibition on creating new agent profiles remain unchanged.
- **Git operation boundary:** changes are made through the GitHub integration. No native local `git pull` is claimed.


## 2026-12-07 — Post-PR #54 synchronization

- **Master HEAD:** `b0a6b6c1feaa80115b51187006e0e866410c1466`; this is the merge commit for PR #54.
- **PR #54:** MERGED. The descriptive CPU timing analyzer, seven unit tests, and analyzer-enabled Linux/GCC smoke workflow are now part of master.
- **PR #54 PR checks:** Python #47721243715, CPU timing smoke #47721243467, SHA-02 #47721243554, full-header integration #47721243466 and TupleHash #47721243506 all SUCCESS.
- **Post-merge master checks:** Python #47721259946 and CPU timing smoke #47721260086 both SUCCESS.
- **PR #55:** OPEN, documentation-only. It synchronizes the root README, project-state log, phase-lock record, cryptography and CPU-jitter documentation, and validation/implementation indexes. It does not duplicate PR #54's code changes.
- **PR #55 checks:** Python #47721362265 SUCCESS; SHA-02 #47721362214 SUCCESS; full-header #47721362329 SUCCESS; TupleHash #47721362258 SUCCESS; CPU timing #47721362239 Linux/GCC job SUCCESS, Windows/MSVC job was still in progress at the last job read.
- **Current branch:** `research/cpu-timing-analysis-r1`, one merge commit behind master because PR #54 merged during documentation work. GitHub reports PR #55 as mergeable; no force-push or history rewrite was performed.
- **Review queue:** Issues #4, #5 and #7 remain OPEN / UNASSIGNED; no independent external review result is claimed.
- **Phase locks:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture NOT ACCEPTED.


## 2026-12-07 — Current verified state after PR #56

- **Observed master HEAD:** `bf0bec043ee8b096ae785f27b6f88520150b7138`, PR #56 merge commit.
- **PR #54:** merged the descriptive timing analyzer, initial seven tests and analyzer-enabled smoke workflow.
- **PR #56:** merged metadata-sidecar integrity hardening and five additional regression cases; total analyzer-specific tests: **12**.
- **PR #56 CI:** Python #47721859201 SUCCESS; CPU timing smoke #47721859131 SUCCESS, including Linux/GCC analysis execution and Windows/MSVC compile/CLI; SHA-02 #47721859178 SUCCESS; full-header #47721859093 SUCCESS; TupleHash #47721859142 SUCCESS.
- **PR #55:** superseded because its branch did not contain the concurrent PR #56 merge. Its eight documentation changes are being carried forward from fresh master on PR #57; no forced update or history rewrite was performed.
- **PR #57:** documentation-only synchronization against the current master snapshot.
- **CPU analyzer behavior:** validates the probe CSV, sample ordering/configuration, sidecar schema and required metadata; checks declared sample count, iterations and working-set size against actual CSV data; records source checksums and descriptive statistics. Malformed or mismatched sidecars are rejected.
- **Interpretation boundary:** descriptive statistics and metadata agreement do not establish randomness, min-entropy, SP 800-90B conformance or cryptographic security. No measurement from the Kapitány's PC is claimed.
- **Independent review queue:** Issues #4, #5 and #7 remain OPEN / UNASSIGNED; no independent external audit is claimed.
- **Governance:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture NOT ACCEPTED. Existing scoped Copilot authorization is unchanged; no active reviewer session is claimed.
- **Repository operation:** GitHub integration was used; no native local `git pull` is claimed.


## Historical checkpoint — after PR #57 (superseded by PR #58)

- **Observed master HEAD:** `d3afbd712d79558a8db9eeae476dd4952907ee6b`, merge commit for PR #57.
- **PR #57:** merged the documentation baseline update; Python #47722153429, CPU timing #47722153442, SHA-02 #47722153472, full-header #47722153540 and TupleHash #47722153512 all SUCCESS.
- **PR #55:** closed without merging as superseded; its stale branch was not force-pushed or merged.
- **PR #58:** new documentation-only continuation from the current master. It refreshes CPU timing-jitter, cryptography, implementation and validation indexes and corrects the root status from PR #57 to PR #58.
- **CPU timing analyzer:** code remains on master from PR #54/#56. It provides descriptive statistics, raw-file SHA-256 checksums, strict metadata-schema checks, and CSV/sidecar consistency validation. Twelve analyzer-specific regression tests passed in PR #56's Python CI run #47721859201.
- **CPU timing smoke:** PR #56 Linux/GCC and Windows/MSVC jobs passed in run #47721859131. These are build/CLI/smoke checks, not evidence of entropy quality.
- **No hardware result:** no measurement from the Kapitány's own PC has been collected. No ARAKR min-entropy estimate or SP 800-90B assessment exists.
- **Independent review queue:** Issues #4, #5 and #7 remain OPEN / UNASSIGNED; no independent external audit is claimed.
- **Governance:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture NOT ACCEPTED. Existing scoped Copilot authorization is unchanged; no active reviewer session is claimed.
- **Repository operation:** all changes are made on dedicated branches through the GitHub integration; no native local `git pull` is claimed.


## Current verified baseline after PR #58 — 2026-12-07

- **Master baseline:** `b404cd59812246f8159900668a76063a59162151`, the PR #58 merge commit.
- **PR #58:** merged; documentation-only. Its scope was the CPU-jitter research note, cryptography/implementation/validation indexes, and status synchronization.
- **PR #58 verification at the recorded snapshot:** Python research workflow runs #475 and #476 completed successfully; CPU timing smoke runs #72 and #73 also completed successfully. All four recorded PR #58 push workflow runs are now SUCCESS.
- **CPU timing research:** RDTSCP probe and descriptive analyzer are implemented. The 12 analyzer-specific tests and PR #56 Linux/GCC + Windows/MSVC smoke checks passed. No measurement from the Kapitány's PC and no ARAKR min-entropy estimate are recorded.
- **AI model fingerprint:** requirements are documented, but no canonical schema, parser, real checkpoint fingerprint, signed manifest or independent parser exists.
- **Long-horizon directions:** direct oscillator/PLL phase noise (5%), AI model-weight fingerprint (20%), AI-generated public parameters (10%), GI-WIDEPIPE/GI-ULTRAPIPE (5%), and integrated AI–GI–CRYPTO architecture (10%) remain separate active research proposals. See `09_RESEARCH_PROPOSALS/ARAKR_RESEARCH_ROADMAP_R1.md`.
- **Independent review:** Issues #4, #5 and #7 remain OPEN / UNASSIGNED. No completed independent third-party audit is claimed.
- **Governance:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture NOT ACCEPTED. No lock or agent authorization changed as part of PR #58.
- **Documentation correction:** the root dashboard and proposal index now explicitly cross-reference all five longer-horizon directions so they cannot be mistaken for deleted or completed work.


## SHA-02 C1 native Core midstate result — 2026-12-07

- **Status:** EXECUTED_TEST / CI_PASS in [dedicated Core C1 workflow #14](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47725518058).
- **Pinned upstream:** Bitcoin Core v27.0, `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.
- **Runner/toolchain:** Ubuntu 26.04, Linux x86_64, GCC 15.2.0.
- **Observed Core internal state:** one-shot and 13+51 buffered writes both returned `bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b`, matching the immutable MASTER-R1 C1 value.
- **Other PR #61 CI:** SHA-02 reference #99, full CBlockHeader integration #79, Python #508, TupleHash independent cross-check #29, CPU timing Linux/GCC + Windows/MSVC #105 — all SUCCESS.
- **PR:** [#61 — SHA-02 C1 native Core midstate verification](https://github.com/NagyLP/ARAKR-RESEARCH/pull/61). MERGED at `7a5d7df7f710898b56000cf084efbde30723f9c1`.
- **Remaining:** independent source audit Issue #7 remains OPEN / UNASSIGNED; historic R8 provenance remains unresolved; complete node build is not claimed.
- **Research estimate:** SHA-02 work-package progress updated from 80% to **82%**. This is a scoped engineering-completion estimate, not confidence, security strength or production readiness.


## Current verified master state after PR #61 — 2026-12-07

- **Master HEAD:** `7a5d7df7f710898b56000cf084efbde30723f9c1`, merge commit for PR #61.
- **PR #61:** MERGED; current root README and SHA-02 audit record the 82% scoped estimate and native Core C1 result.
- **Post-merge Actions:** Python suite #520 SUCCESS; CPU timing probe build/smoke #117 SUCCESS (Linux/GCC and Windows/MSVC).
- **PR-required Actions on the merged head:** C1 #25, SHA-02 Core reference #103, full CBlockHeader #83, Python #519, TupleHash #33 and CPU timing #116 all SUCCESS.
- **Native C1 result:** one-shot and 13+51 buffered Core `CSHA256::Write()` calls both read `bc909a336358bff090ccac7d1e59caa8c3c8d8e94f0103c896b187364719f91b`.
- **192-round trace:** CSV and canonical JSONL archives exist and were regenerated/verified; historic R8 provenance remains unresolved.
- **Independent review:** Issue #7 remains OPEN / UNASSIGNED. Two Copilot prompts were posted, but no active Copilot session or independent report was observed; assignment API returned 403.
- **Governance:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture NOT ACCEPTED.


## Post-merge CI correction — 2026-12-07

- PR #64 was merged by repository owner NagyLP at `0b9b1568f9bc7fd046d40489c0a2609b61bf4468`; no merge action was initiated by the assistant.
- PR #64's initial Python Actions run failed because the suite lacked NumPy, which is imported by `test_scalar_tensor_probe.py` added in PR #63.
- Follow-up branch commit `a315b5ad688db5017ab1c86cea3232376608fc2d` installed pinned `numpy==2.3.3` and `pytest==8.4.2`. Push workflow run [#47929012416](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929012416) passed all 74 tests collected by unittest, generated 192 ISR01 round records and uploaded artifact #16107323420.
- Audit nuance: `test_scalar_tensor_probe.py` contains pytest-style free test functions, which `unittest discover` imports but does not execute. PR #66 adds an explicit pytest command; run [#47929456813](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929456813) executed all seven and found 6 pass / 1 fail (`test_evolve_field_no_nan_or_inf`, deterministic runaway to Inf).
- The action/field equation in `EXTENDED_FIELD_THEORY_SPEC.md` and the probe's homogeneous ODE have a plausible sign-convention mismatch under the common (-+++) metric, but the spec does not state signature or fully normalize the coupling. The probe also labels symmetric Cauchy proxy noise in relation to a Landau-noise proposal. Issue #67 records these blockers. No source equation, code, test threshold or output has been changed to force a pass.
- At the time of this CI review PR #66 was DRAFT / BLOCKED; GitHub later reports it was merged by NagyLP at `2026-12-07T22:07:06Z`, merge commit `2e64901f185bb6ea024f10278e1ed5dd15c5d7cb`. The exact trigger is not inferred; the assistant did not invoke the merge endpoint.
- PR-head checks on the final PR #66 commit succeeded for SHA-02 Core reference #47930214478, full CBlockHeader integration #47930214644, TupleHash #47930214555 and CPU smoke #47930214618. Python run #47930214472 failed on the scalar-tensor test.
- After merge, master Python run [#47930512450](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512450) failed at the same pytest step; master CPU smoke [#47930512358](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512358) passed. Current research CI is therefore NOT ALL GREEN.
- CL-007 and independent proof review remain open; no mathematical acceptance status is upgraded by these CI runs.


## Scalar-tensor probe blocker — 2026-12-07

- Explicit pytest run [#47929456813](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929456813): **6 passed, 1 failed**. The failing seeded 500-step test reaches non-finite values.
- The source spec gives `□F - V'(F) + ξRF = η`; the numerical code uses `F¨ = +V'(F) - ξRF + noise` with `R=-F`. Under the conventional (-+++) signature, the homogeneous d'Alembertian is `□F=-F¨`, suggesting opposite deterministic signs; however, the source does not explicitly declare metric signature/coupling normalization. This remains a diagnosis, not an accepted correction.
- `landau_noise()` samples a symmetric Cauchy proxy, not the Landau distribution. This naming/model distinction is also recorded in [Issue #67](https://github.com/NagyLP/ARAKR-RESEARCH/issues/67).
- PR #66 was subsequently merged by repository owner NagyLP at `2e64901f185bb6ea024f10278e1ed5dd15c5d7cb`; this merged only the CI dependency/test-discovery and documentation changes, not a scalar-tensor equation/code correction. Issue #67 remains OPEN. Do not mask the instability by clipping, skipping the test or weakening its assertion.


## Verified master state after PR #66, before PR #68 — 2026-12-07

- **Master HEAD:** `2e64901f185bb6ea024f10278e1ed5dd15c5d7cb`.
- **PR #66:** GitHub reports merged by NagyLP at `2026-12-07T22:07:06Z`; merge commit #66. No merge endpoint was called by the assistant. The exact merge trigger is not inferred from the metadata.
- **Master Python Actions:** [#47930512450](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512450) FAILED because the explicit pytest step reports 6 passed / 1 failed in `test_evolve_field_no_nan_or_inf`. This is a known scalar-tensor model issue, not an ISR01 round-inversion failure.
- **Master CPU smoke:** [#47930512358](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512358) SUCCESS.
- **PR #66 final-head checks:** SHA-02 Core reference #47930214478, full CBlockHeader #47930214644, TupleHash #47930214555 and CPU timing #47930214618 SUCCESS; Python check #47930214472 FAILED on the same scalar-tensor test.
- **Blocking physics audit:** Issue #67 now records the scalar equation's missing `1/(8πG)` normalization unless redefined, the metric variation's required `(1+ξF²)Gμν` and derivative terms, the unmatched cosmological constant, the overclaimed separate conservation statement, metric-signature ambiguity, and Cauchy-vs-Landau terminology.
- **No model fix was made.** No scalar action, field equation, code, test threshold, or failure output was altered to force a green result. Issue #67 requires an explicit model decision and independent variation.
- ISR01 tests remain locally 13/13 PASS; the earlier CI run #47929012416 generated the validated 192-record ISR01 artifact. CL-007 and independent proof review remain open.


## Post-merge verification — PR #68 — 2026-12-07

- **PR #68:** documentation-only synchronization; merged by rebase at 2026-12-07T22:14:07Z.
- **Current master HEAD:** 0d6c9a84d3db949f07f7934fcaea9779b6711f3a.
- **PR #68 checks:** Python research #47931647444 FAILED on the known Issue #67 scalar-tensor test (6 passed / 1 failed); TupleHash #47931647458 SUCCESS; SHA-02 Core reference #47931647492 SUCCESS; full CBlockHeader integration #47931647481 SUCCESS; CPU timing probe build/smoke #47931647413 SUCCESS.
- **Post-merge master Python:** run [#47931825055](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47931825055) FAILED. Dependency installation and all 74 unittest-discovered tests passed; the explicit pytest step again failed test_evolve_field_no_nan_or_inf because the seeded trajectory contains Inf. The subsequent ISR01 trace-generation and upload steps were skipped on this run.
- **Post-merge master CPU:** run [#47931824865](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47931824865) SUCCESS on Linux/GCC and Windows/MSVC.
- The previously uploaded ISR01 artifact #16107323420 remains the prior successful artifact from run #47929012416; this failed master workflow did not regenerate it.
- **Issue #67 remains OPEN.** No scalar-tensor action, equation, implementation, test threshold or output was modified. Do not mask the instability. CL-007 remains OPEN_NOT_PROVEN; independent SHA-256 inverse proof review remains outstanding.
- PR #68 also added the checked NIST FIPS 180-4 publication-status note to the SHA-256 proof reference and cryptography index.

## 2026-12-08 — GI dimensional closure operationalized (ARAKR-PROP-DIM-001 / ARAKR-GI-NORM-001)

Kapitány approved all five proposal points (H_stability ∈ [0,1]). NORMALIZED_VARIANT_R1 spec,
PHILOSOPHY.md separation and dimensional probe (14 tests; sandbox 14/14 PASS) registered via PR.
Original SOURCE_FACT untouched; gamma(t) recovery (GI-S01), GI ratio link (GI-S08) and
stabilization (R2) remain open. No phase lock changed.


## CL-007 elimination verification extension — pre-PR #90 — 2026-12-13

- Observed master baseline: a1ac9bc4a80b26d393ce0bd4cd06fb3cb8ef2c7c (PR #89).
- New branch: research/cl007-elimination-and-negative-archive-r1.
- Added cl007_elimination.py as a wrapper over the existing elim1/elim2/elim3 formulas. It normalizes target and free words modulo 2^32, reconstructs all eight state words, verifies all eight output words, and exposes the reduced first-r-coordinate residual map G_r.
- Added test_cl007_elimination_verification.py. Planned/executable coverage: 200 deterministic random states at each r=1,2,3; six edge states; arbitrary target/free-word tail-equation checks; exact residual/full-output equivalence; modulo-2^32 normalization; and both forward/inverse round-trip identities through r=64.
- Added CL-032..CL-039 claim rows. Test claims remain PENDING until the current PR head's actual GitHub Actions run and complete output are archived.
- Archived the supplied preliminary review note with its original NOT INDEPENDENTLY CERTIFIED limitation. It is not accepted as independent mathematical review.
- Added 10_RESEARCH_NEGATIVES with an empty register, a required record template and an explicitly unexecuted GI-NR-001 illustration. No hypothetical result is recorded as an actual experiment.
- Corrected T3 terminology to additive subgroup (not F2 vector subspace), clarified the r=4 coefficient-2 non-invertibility scope, and removed the unsupported wall-clock estimate for the 2^48 heuristic.
- Research boundary: r=3 reconstruction is not an r=3 collision. CL-031 remains OPEN; CL-007 remains OPEN_NOT_PROVEN.


## CL-007 explicit elimination cascade — branch-push execution evidence — 2026-12-13

- **Branch:** research/cl007-elimination-and-negative-archive-r1.
- **Pre-PR master baseline:** a1ac9bc4a80b26d393ce0bd4cd06fb3cb8ef2c7c (PR #89).
- **Implementation/test SHA executed:** 3c70f65914f565bc143a8f7fe5e75832ac2d9e5f.
- **Current branch head at this record:** a088bc51e1a41bde9ff939d4819c276e3da859a4; the intervening commits after the test SHA changed documentation and claim-status records only. The new implementation/test files were unchanged.
- **Python Actions run #49042104414:** SUCCESS; GitHub-hosted Ubuntu / Python 3.13.18; dependency installation of numpy==2.3.3 and pytest==8.4.2 succeeded; unittest discovery **113 tests in 0.702s, OK**. All 12 tests in test_cl007_elimination_verification.py reported ok.
- **Explicit pytest groups:** scalar-tensor, GI dimensional probe, CL-007 one-round and CL-007 two-round all SUCCESS.
- **ISR01 trace:** the same workflow generated 3 compression traces / 192 round records, RESULT=PASS, and uploaded artifact #16645950969 (15,752 bytes; GitHub artifact digest sha256:21c9ea4ab370aea544c91063f1bf2545e4278344ece6744a309000f86e126f44; expiry 2027-03-12).
- **CPU smoke run #49042104427:** SUCCESS; Windows x64/MSVC build/CLI and Linux x86-64 build/structural smoke passed.
- **CL-033..CL-035:** EXECUTED_PASS for the r=1,2,3 complete-state reconstruction tests. **CL-037:** EXECUTED_PASS for both forward/inverse composition orders on 100 test states at r=1,2,3,4,8,64. **CL-038/039:** implementation and residual-map behavior CI-executed; independent proof review remains pending.
- **Negative-results archive:** 10_RESEARCH_NEGATIVES contains the classification policy, blank register, record template and an explicitly NOT_EXECUTED GI-NR-001 example. No fictitious GI outcome is registered.
- **Review status:** the supplied mathematical review is archived as PRELIMINARY / NOT INDEPENDENTLY CERTIFIED. Independent CL-007 review remains unassigned.
- **Non-claims:** r=3 reconstruction does not establish an r=3 collision. CL-031 remains OPEN; CL-007 full 64-round compression injectivity remains OPEN_NOT_PROVEN.


## Post-merge verification — PR #90 — 2026-12-13

- **PR #90:** GitHub reports merged by repository owner NagyLP at 2026-12-12T23:51:24Z; merge commit 2dd4e2d1e48432319f76b8a34139cc4b305d5bfe. The assistant did not invoke the merge endpoint.
- **Current master HEAD:** 2dd4e2d1e48432319f76b8a34139cc4b305d5bfe.
- **PR Python check #49042426318:** SUCCESS; all 113 unittest tests and all four explicit pytest groups passed.
- **PR SHA-02 Core reference #49042426273:** SUCCESS, all five jobs passed.
- **PR full CBlockHeader integration #49042426239:** SUCCESS.
- **PR TupleHash cross-check #49042426300:** SUCCESS.
- **PR CPU smoke #49042426220:** SUCCESS, Linux and Windows jobs passed.
- **Post-merge master Python #49042439485:** SUCCESS; 113 unittest tests in 0.680s, OK; all 12 elimination tests passed; scalar-tensor, GI-dimensional, CL-007 one-round and CL-007 two-round pytest groups passed; ISR01 192-record generation/upload passed.
- **Post-merge master CPU smoke #49042439386:** SUCCESS, Linux x86-64 build/structural smoke and Windows x64/MSVC build/CLI passed.
- **Post-merge artifact:** ID 16646200830, name isr01-genesis-trace-2dd4e2d1e48432319f76b8a34139cc4b305d5bfe, size 15,752 bytes, created 2026-12-12T23:51:43Z, expiry 2027-03-12T23:51:26Z, GitHub artifact digest sha256:754667c265effa7d4f51bdbf102c2f7d75d1778394ccaeb6d794e2c7329acd0a.
- **Issue #7:** remains OPEN / UNASSIGNED. The review queue and issue comment now include T1–T5, the explicit elimination cascade, T3 additive subgroup wording, and the distinction between reconstruction and collision.
- **CL-031:** remains OPEN; no r=3 collision is claimed. **CL-007:** full 64-round compression injectivity remains OPEN_NOT_PROVEN. Supplied review note is PRELIMINARY / NOT INDEPENDENTLY CERTIFIED.


## CL-007 10,000-sample stress extension — 2026-12-13

- Branch: research/cl007-10k-stress-validation-r1.
- Branch base: master 9f13d9fd38261fd735fff1569145855d7368fe6b.
- Workflow change: add an explicit 10,000-iteration-per-depth audit step to python-research-tests.yml; keep 200-sample unittests as the fast regression layer.
- Python Actions #49043850408 on commit 6ab9c791bcdb793be6e0e8e90b162017fdd3eb55: SUCCESS; 113 unittests in 0.405s, OK.
- Stress result: r=1,2,3 each 10,000/10,000 reconstruction, 10,000/10,000 eliminated-tail and 20,000/20,000 residual checks; AUDIT: PASS.
- Total workload across depths: 30,000 known-preimage cases; 30,000 arbitrary-target/free-word cases; 60,000 residual checks.
- CPU smoke #49043850437: SUCCESS, Linux and Windows.
- ISR01 artifact #16645758188: 15,753 bytes; GitHub digest sha256:fac28b0409f15738bb72a9135cb32b4978344e5152d7fe962d17f4e12a91e516.
- Claim CL-040: EXECUTED_PASS; independent mathematical review remains pending.
- Interpretation limit: the 10k run is deterministic finite implementation testing. It is not a universal proof and not an r=3 collision search.



## PR #92 — 10,000-sample CL-007 stress audit and post-merge verification — 2026-12-13

- PR #92 was squash-merged at 40c30a901a177448a9b78e2db9503090055baa8c. Current master HEAD verified at the same SHA.
- Python PR check #49044005750 and post-merge master check #49044085971: SUCCESS. Both report 113 unittest tests passing and the explicit 10k stress step passing.
- At each r=1,2,3: 10,000/10,000 known-preimage reconstructions; 10,000/10,000 eliminated-tail constraints; 20,000/20,000 residual checks; AUDIT: PASS.
- CPU PR check #49044005744 and post-merge master check #49044086054: SUCCESS, Linux and Windows/MSVC.
- SHA-02 Core reference #49044005791 all five jobs SUCCESS; full CBlockHeader #49044005752 SUCCESS; TupleHash #49044005751 SUCCESS.
- Post-merge ISR01 artifact #16645379392, 15,753 bytes; GitHub digest sha256:19ae9bcada0979050612186b01c8bab12a9c2ba1be4a83561468bac0cd7aa178; expires 2027-03-13.
- CL-040 remains EXECUTED_PASS; independent mathematical review remains pending.
- The 10k deterministic finite audit does not prove a universal identity and does not search for an r=3 collision. CL-031 remains OPEN; full CL-007 remains OPEN_NOT_PROVEN.



## PR #93 and #94 — post-merge verification — 2026-12-13

- PR #93 merge commit: 8b60a7c7e2639e966c4e19a30b6efc6dc62adc89. Post-merge Python #49044276197 and CPU #49044276162 both SUCCESS.
- PR #94 merged by repository owner NagyLP at 2026-12-13T00:13:31Z; merge commit / current master HEAD: 836fff1809b14b3f17e6345964ac426d68b86f09.
- PR #94 checks: Python #49044408951 SUCCESS; SHA-02 Core reference #49044408950 SUCCESS; full CBlockHeader #49044408988 SUCCESS; TupleHash #49044408956 SUCCESS; CPU #49044408967 SUCCESS (Linux and Windows).
- Post-merge master Python #49044457957 SUCCESS: 113 unittest tests in 0.667s, OK; 10k stress audit at each r=1,2,3 passed: 10,000/10,000 reconstruction, 10,000/10,000 tail and 20,000/20,000 residual checks.
- Post-merge master CPU #49044457939 SUCCESS on Linux and Windows/MSVC.
- Post-merge ISR01 artifact #16646955556, 15,751 bytes, GitHub digest sha256:b7bb0201ac40526859a9f1905b9633d17a626c731e432f17b0fefa9749d393b9; expires 2027-03-13.
- PR #94 adds a proposal only: ARAKR-PROP-IDENT-001. It is NOT IMPLEMENTED and does not open a research phase. It distinguishes feasibility, one-candidate reconstruction, full inversion and property-wise identifiability over the complete preimage fiber.
- No solver-based per-coordinate recovery result or r=3 collision is claimed. CL-031 remains OPEN; full CL-007 remains OPEN_NOT_PROVEN.



## PR #95 — final master synchronization — 2026-12-13

- PR #95 squash merge commit / observed master baseline at this snapshot: b97d40a563cde27a4633c0679fc507d0765bb321.
- PR #95 checks: Python #49044612709 SUCCESS; CPU #49044612775 SUCCESS (Linux and Windows); SHA-02 reference #49044612741 all jobs SUCCESS; full CBlockHeader #49044612751 SUCCESS; TupleHash #49044612732 SUCCESS.
- Post-merge master Python #49044682475 SUCCESS: 113 unittest tests in 0.718s, OK; 10k CL-007 audit r=1,2,3 all PASS with 10,000/10,000 reconstruction, 10,000/10,000 eliminated-tail and 20,000/20,000 residual checks at every depth.
- Post-merge master CPU #49044682938 SUCCESS (Linux and Windows/MSVC).
- Post-merge ISR01 artifact #16646850945, 15,753 bytes; GitHub digest sha256:5e40e2b1cdba96cc90fd6708b031ad7034a005f708dacfc3c6072a7c7a05c859; expires 2027-03-13.
- Current open PR count at verification: zero.
- ARAKR-PROP-IDENT-001 is an experimental prototype: exhaustive reference and finite-integer Z3 toy adapter implemented; PR/master CI pass. Independent review remains pending; no CL-007 bit-vector backend yet.
- CL-031 remains OPEN; full CL-007 remains OPEN_NOT_PROVEN; independent mathematical review remains pending.



## 2026-12-13 — Mandatory negative-results rule and Z3 toy adapter

- **Kapitány instruction:** make the existing 10_RESEARCH_NEGATIVES/ the mandatory canonical archive for all research tracks.
- **Rule:** 00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md; no second archive or parallel register is created.
- **Canonical archive:** 10_RESEARCH_NEGATIVES/README.md, NEGATIVE_RESULTS_REGISTER.csv, NEGATIVE_RESULT_TEMPLATE.md, and the GI-NR-001 illustrative NOT_A_RESULT record.
- **PR #99 merge commit:** 4f7f2e9e8ed2adf628fcd26d21867abea60f4213.
- **Z3 adapter full paths:** 04_IMPLEMENTATIONS/Python/finite_fiber_z3.py, 04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py, 05_VALIDATION/test_finite_fiber_z3.py.
- **Z3 specification:** 05_VALIDATION/FINITE_FIBER_Z3_ADAPTER_R1.md.
- **CI failure:** Python Actions #49048724111 failed during unittest import with ModuleNotFoundError: No module named z3; 127 tests attempted, one import error. No Z3 query ran.
- **Classification:** TECHNICAL_FAILURE; not NR-01..NR-07, not a mathematical counterexample and not evidence for/against a hypothesis. Original run retained.
- **Correction under PR #100:** pin z3-solver==5.5.0.0 and execute the adapter demo explicitly in .github/workflows/python-research-tests.yml. CI validation pending; do not mark the adapter EXECUTED_PASS before PR and post-merge master runs pass.
- **Scope:** Z3 adapter uses finite bounded integer arithmetic for toy models; it is not the CL-007 32-bit bit-vector backend. No r=3 collision or 64-round injectivity result is claimed.
- **Governance:** SHA-03 and ARAKR training remain LOCKED; no research phase opened; no new agent created/activated; final architecture not accepted.


## 2026-12-13 — PR #100 corrected Z3 validation and post-merge master result

- **PR #100:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/100.
- **PR #100 merge commit / resulting master HEAD:** 0b4f6bdc129f71ac23aa05570b72eed33ba77130.
- **PR head tested:** 9e28e7174f017a931cbaf848cea67c0dfe50c808.
- **Python CI PR run:** [#49049104264](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049104264) — SUCCESS; 138 tests in 0.735 s, OK.
- **Python CI post-merge master run:** [#49049108921](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049108921) — SUCCESS; 138 tests in 0.829 s, OK.
- **Z3 dependency:** z3-solver==5.5.0.0, installed from the pinned workflow requirement under CPython 3.13.18.
- **Z3 demo:** executed and passed on both PR and master. For observations 0,1,2, all three returned preimages matched the complete exhaustive reference; observation 9 returned the empty fiber as UNSAT. Every enumeration terminated completely.
- **Property results for observation 1:** a=AMBIGUOUS; b=AMBIGUOUS; (a+b) mod 3=UNIQUE. Solver witnesses were recomputed through the Python forward function.
- **Toy global injectivity:** NONINJECTIVE; solver witness ((1,1),(2,0)) maps to output 2. This applies only to F(a,b)=(a+b) mod 3 on Z3 x Z3, not SHA-256.
- **Formula SHA-256:** y=0 4ca8d7fe76e1a87fd88b2e6bb97e8c6e4128f90a671825a36907f606e17dbcdc; y=1 f4a71f8467fab4b650d293db22849952e0b00b8eaab9aa0911aa743ab784f893; y=2 71e0f97c56099cc6514d45812c9bcc818fd314e6a184fa5cecac848892648016; y=9 4e9633738f94c731e1d80224f57d4637582f2f7329b84968b46c17e11670d726.
- **Property ambiguity formula SHA-256:** a a17d1c632454779c09a11406b2f107921d9279916b17bc4d0756aa982f654381; b a9941e77bd1ca9b96c537b9cccc42333788e5d834b9a40777a2c23fe03b8ecf2.
- **Toy injectivity formula SHA-256:** a2cc93f051998df8b7f0494d876dc3ad13912ae7a33aeeee2bc653d25ec9a5b0.
- **Existing CL-007 10k audit:** r=1,2,3 all PASS in both Python runs; reconstruction 10,000/10,000, tail 10,000/10,000, residual 20,000/20,000 per depth.
- **CPU PR run:** [#49049104245](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049104245) — Linux/GCC and Windows/MSVC SUCCESS.
- **CPU post-merge master run:** [#49049108847](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049108847) — Linux/GCC and Windows/MSVC SUCCESS.
- **Other PR checks:** SHA-02 [#49049104205](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049104205), full CBlockHeader [#49049104222](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049104222), TupleHash [#49049104253](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049104253) all SUCCESS.
- **Next gate:** independent review of the Python/Z3 integer model correspondence, then exact SHA-256 bit-vector encoding. CL-007 r=3 collision and full 64-round injectivity remain OPEN / NOT PROVEN.
- **Earlier failure preserved:** PR #99 run #49048724111 remains TECHNICAL_FAILURE due to missing Z3 dependency; corrected PR/master runs pass. No scientific negative conclusion is drawn from the initial dependency error.


## 2026-12-13 — PR #102: CL-007 exact 32-bit BitVec forward-model validation

- **PR:** https://github.com/NagyLP/ARAKR-RESEARCH/pull/102
- **PR head tested:** ae9a1f20422f052daaa3b6f462afadf262cc0da2
- **PR merge commit / resulting master HEAD:** 863bbe47a2b6651a4136a01d15f48dde5461f1b7
- **Implementation:** 04_IMPLEMENTATIONS/Python/cl007_bitvector.py
- **Demo:** 04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py
- **Tests:** 05_VALIDATION/test_cl007_bitvector.py
- **Specification:** 05_VALIDATION/CL007_BITVECTOR_MODEL_R1.md
- **Python reference:** 04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py
- **Workflow:** .github/workflows/python-research-tests.yml
- **Pinned dependency:** z3-solver==5.5.0.0; CI CPython 3.13.18; runtime Z3 engine 5.5.0.
- **Python PR Actions:** #49050227988 — SUCCESS; 147 tests in 1.445 s, OK.
- **Python post-merge master Actions:** #49050310446 — SUCCESS; 147 tests in 1.384 s, OK.
- **Forward-equivalence demo:** seed 20261213; fixed abc schedule; six states each for r=1,2,3 and two states for r=64; all eight symbolic 32-bit output words matched Python reference; BITVECTOR_MODEL_AUDIT: PASS.
- **Archived r=1/r=2 witness formula checks:** known alternate state explicitly pinned; symbolic and Python recompression PASS. r=1 executed formula SHA-256 b3a09ec3dbd1a7f256f628295ef739ae8d4110674861d6ab7f30c6f2822e3995; r=2 executed formula SHA-256 1e3557aee32c90cda6a7f6acd1d1d7dee3d64f8fac026ae17940e3d390835d53. These checks accept pre-existing witnesses; they are not unconstrained solver discoveries.
- **PR CPU:** #49050228145 — SUCCESS, Linux/GCC and Windows/MSVC.
- **Master CPU:** #49050310448 — SUCCESS, Linux/GCC and Windows/MSVC.
- **Other PR checks:** SHA-02 #49050227990, full CBlockHeader #49050228029, TupleHash #49050228043 — all SUCCESS.
- **Existing CL-007 10k audit:** r=1,2,3 all PASS in PR and master Python workflows, with 10,000 reconstructions, 10,000 eliminated-tail checks and 20,000 residual checks at each depth.
- **Explicit non-claims:** r=3 collision search NOT RUN; 64-round injectivity query NOT RUN; no unconstrained r=1/r=2 alternate-preimage search executed; no SHA-256 message/digest collision claim.
- **Next gate:** independent review of the Python/BitVec model, then unconstrained r=1/r=2 fixed-target queries; only after those should the r=3 fixed-target two-state query be attempted.
- **Independent review:** PENDING. CL-031 remains OPEN; full CL-007 64-round compression injectivity remains OPEN_NOT_PROVEN.


## 2026-12-13 — CL-007 differential and bidirectional branch

- **Base master:** `e311899e13a2d9c2cc8234a02bf42f0eea0146fb`.
- **Branch / PR:** `research/cl007-differential-bidirectional-r1`; [PR #104](https://github.com/NagyLP/ARAKR-RESEARCH/pull/104) MERGED to master. Merge commit: `6a860adf36af35b27a53adeea77b1b0a10296577`.
- **New differential engine:** `04_IMPLEMENTATIONS/Python/cl007_differential.py`; exact one-bit Boolean derivatives for P_r and C_r, modular/XOR differences, collision identity and T3-constrained Z3 BitVec query.
- **New bidirectional engine:** `04_IMPLEMENTATIONS/Python/cl007_bidirectional.py`; exact forward/inverse working-state rounds and fixed-target midpoint equation.
- **Experiment runner:** `04_IMPLEMENTATIONS/Python/cl007_differential_demo.py`; 10 s limit per query, independent Python/BitVec witness checks, and exact SMT-LIB + JSON + schedule-manifest output under `build/cl007-differential-results/` for a 90-day Actions artifact.
- **Executed result:** unpinned T3 search found r=1 and r=2 free-start compression collision witnesses under the fixed padded-`abc` schedule. Canonical PR run: r=1 30.428 ms, formula SHA-256 `dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66`; r=2 4,084.922 ms, formula SHA-256 `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`.
- **Independent checks:** both witnesses passed a separate Python round implementation through `sha256_round_inverse.py` and the Z3 BitVec forward model in `cl007_bitvector.py`. Full words and outputs: `05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`. Canonical experiment run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237).
- **Additional master witness:** post-merge master run #49054641895 found a second distinct r=2 collision pair in 4,805.499 ms using the same formula SHA-256 `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`. Both states passed independent Python-round and BitVec forward checks. Full vectors and master artifact integrity: `05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`; artifact [#16650694181](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895/artifacts/16650694181), ZIP SHA-256 `787024ab4104b6c543544d760c79559fa388d0acaae7d024bb338f29a2d32aae`.
- **Direct / backward controls:** direct fixed-target and bidirectional midpoint formulas returned UNKNOWN / timeout at 10 s; no UNSAT result. No speedup claim.
- **Regression CI:** Canonical Python run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237) passed 159 tests, including the one-bit Boolean derivative and discovered-witness regression; BitVec demo and 10k r=1,2,3 stress audit passed. Exact SMT formulas archive: [#16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326).
- **Unrun:** no r=3 search; no 64-round compression injectivity query; no SHA-256 digest/message collision.
- **Independent review:** pending for T1-T5 and the differential/midpoint formula semantics.
- **Bitcoin terminology:** `02_CRYPTOGRAPHY/BITCOIN_ECDLP_AND_POINCARE_DISTINCTION_R1.md` separates address decoding, hash-preimage recovery, secp256k1 ECDLP and the Poincare theorem; classical generic ECDLP scale is approximately 2^128 group operations for a 256-bit prime-order group.
- **Post-merge master CI:** Python [run #49054641895](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895) SUCCESS, 159 tests; CPU [run #49054641750](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641750) SUCCESS. BitVec audit and 10k r=1/r=2/r=3 elimination stress PASS.
- **Governance:** no SHA-03 opening, no ARAKR training, no agent creation/activation, no final-architecture acceptance. The canonical negative-results archive is unchanged.


## 2026-12-13 — PR #105 post-merge state synchronization

- **PR:** [#105 — Docs: record PR #104 merge state](https://github.com/NagyLP/ARAKR-RESEARCH/pull/105).
- **State:** MERGED.
- **Merge commit:** `2602d362fe20e23ce280e2bbccd69a78c7f04ae6`.
- **Changes:** root README and project/command state identify PR #104 as merged.
- **PR validation:** Python, CPU Linux/GCC, Windows/MSVC, SHA-02, CBlockHeader and TupleHash checks passed.


## 2026-12-13 — PR #106 merged and master verified

- **PR:** [#106 — Docs: archive post-merge CL-007 master witness](https://github.com/NagyLP/ARAKR-RESEARCH/pull/106).
- **State:** MERGED by squash; rebase merge is disabled by repository settings.
- **Merge commit:** `fbc742ae1221d38ef6884c1e68219ab39ac4ab68`.
- **PR-head Python run:** [#49055457798](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055457798) SUCCESS, 159 tests; Boolean derivative, collision witness regression, BitVec, T3 differential, 10k stress all PASS.
- **PR-head integrations:** CPU Linux/GCC + Windows/MSVC, SHA-02 Bitcoin Core, CBlockHeader and TupleHash all PASS.
- **Post-merge master:** Python [#49055583380](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055583380) SUCCESS, 159 tests; BitVec audit and 10k r=1/r=2/r=3 stress PASS. CPU [#49055582962](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055582962) SUCCESS.
- **Repeated differential run:** master r=1 29.976 ms and r=2 4,090.011 ms; both returned the canonical PR r=1/r=2 pairs and passed independent Python-round plus Z3 BitVec forward verification.
- **Exact latest master archive:** [#16651900289](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055583380/artifacts/16651900289); 6 SMT-LIB formulas + 6 JSON records + manifest. All formula hashes verified locally. ZIP SHA-256 `1701cf77b1b884bad4a66f033b213294e0b49419f1697c30052856f416934c2c`, matches GitHub's digest.
- **ECDLP note:** the Bitcoin reference now documents the 2^128 generic meet-in-the-middle/Pollard-rho work-factor boundary and explains why two workers do not lower the exponent.


## 2026-12-13 — PR #107 and PR #109 merged; latest master verified

- **PR #107:** [clarify Bitcoin ECDLP two-sided search and final CL-007 master run](https://github.com/NagyLP/ARAKR-RESEARCH/pull/107), merge commit `05a03e30e725105a004455b7eda314a08effef91`. Documentation only. It records the generic BSGS/Pollard-rho work-factor boundary and clarifies that dividing work between two workers changes wall-clock allocation, not the generic exponent.
- **PR #108:** closed without merge after PR #107 advanced master and produced a real documentation conflict. Its unique T3 notation correction was transferred to clean PR #109; no content was lost.
- **PR #109:** [normalize CL-007 T3 Delta sign convention](https://github.com/NagyLP/ARAKR-RESEARCH/pull/109), squash merge commit `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`. The theorem now defines `Delta = H2 - H1 (mod 2^32)` for ordered pair `(H1,H2)`, so `H2 = H1 + Delta`, matching `modular_difference(left,right)` in the implementation. This is a notation/proof-presentation correction; no solver formula, code or result changed.
- **PR #109-head CI:** Python #49056169332, CPU #49056169341, TupleHash #49056169357, SHA-02 #49056169255 and CBlockHeader #49056169310 — all SUCCESS.
- **Post-merge master CI on `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`:** Python [#49056297347](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347) SUCCESS, 159 unittest tests; CPU [#49056297379](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297379) SUCCESS (Linux/GCC and Windows/MSVC).
- **Python validation:** BitVec forward audit PASS; 10,000-sample elimination stress at r=1,2,3 PASS (10,000 reconstructions, 10,000 eliminated-tail checks and 20,000 residual checks at each depth); pytest groups PASS: scalar-tensor 47, GI dimensional 14, CL-007 one-round 12, CL-007 two-round 6.
- **Differential reproduction:** r=1 27.141 ms and r=2 3,835.708 ms. The master run reproduced the already archived main r=1 and r=2 witnesses (Sections 2 and 3 of the validation report); it did not produce a third distinct r=2 pair. The separately archived second r=2 pair remains the result from run #49054641895 (Section 4.2). Both current witnesses passed independent Python-round and Z3 BitVec forward verification.
- **Controls:** direct fixed-target and bidirectional midpoint queries returned UNKNOWN / timeout at 10 s. UNKNOWN is not UNSAT; no midpoint speedup is claimed.
- **CL-007 artifact:** [#16651881906](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347/artifacts/16651881906), 13 entries; ZIP SHA-256 `8329ccf530d4ae7b01bc6e9a62d20b284e8af0a5afd3d4dfe965e1c8ddb41932` matched GitHub and all six SMT-LIB hashes matched their JSON `formula_sha256`. Manifest source revision: `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`.
- **ISR01 artifact:** [#16651279198](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347/artifacts/16651279198), 10 entries; ZIP SHA-256 `f9d30d7415c1249082b8a0ec5e7f15b928f3034f833b9c2773cee9bd042bab8e` matched GitHub. All nine manifest-listed member hashes matched locally; three compression traces contain 64 records each (192 total). Manifest source revision: `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`.
- **Open gates unchanged:** independent review of T1–T5 and differential/midpoint semantics remains pending; no r=3 collision search or 64-round injectivity query executed; SHA-03 and ARAKR training remain LOCKED; no agents activated; canonical negative-results archive unchanged.


## 2026-12-13 — PR #114 merged: CL-007 complete fixed-schedule 64-round query

- **Master HEAD:** `fba7bb38c50394d6760ba5377a8fc0558107deca` (PR #114). The PR adds `cl007_global_injectivity.py`, `cl007_64r_injectivity_demo.py`, `test_cl007_global_injectivity.py`, the preregistration and CI run/archive steps.
- **Python master Actions:** [#49060351343](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343) SUCCESS; 164 unittest tests passed; the dedicated 64-round query and artifact-upload steps succeeded.
- **64-round result:** `UNKNOWN`, `reason_unknown=timeout`, Z3 5.5.0, configured timeout 60,000 ms, elapsed 65,063.122 ms, `complete_domain_query=true`. No collision witness and no injectivity proof. CL-007 remains OPEN_NOT_PROVEN.
- **64-round archive:** [artifact #16653129787](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129787), 111,688 bytes; ZIP digest `26d8774024587b30e0cd79243b96afa919b5c0c0bcc30382a88158a9a1920a16` independently recomputed. SMT-LIB formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` independently recomputed and matched JSON/manifest.
- **Related r=3 query:** T3 differential query returned UNKNOWN/timeout after 60,013.627 ms; no collision witness. Seven-formula artifact [#16653129589](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129589).
- **CPU master Actions:** [#49060351320](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351320) SUCCESS on Linux/GCC and Windows/MSVC build/smoke jobs.
- **Interpretation:** CI success verifies execution and archiving only. UNKNOWN is inconclusive, not UNSAT. This fixed padded-abc schedule query does not establish a result for all schedules or SHA-256 message/digest security. Independent mathematical review remains pending; SHA-03 and ARAKR training remain LOCKED.

## 2026-12-13 — CL-007 runner cleanup rationale and restoration

- At baseline commit `5a9a436bce90296d31306d3716ae8685cdb03d95`, the demo `cl007_64r_injectivity_demo.py` and its test file were present, but `04_IMPLEMENTATIONS/Python/cl007_global_injectivity.py` was absent. Both files imported that missing module; the demo/test pair was therefore incomplete and could not run from that master snapshot.
- Commits `72fbace183f43265d3c62579fae4e30fe90aea22` and `59cb7411ea1fa54a59100ce26ef29098a24a48da` removed the orphaned test and demo files to restore a coherent baseline. This was an implementation/dependency cleanup, **not** a mathematical disproof, solver result, or rejection of the research question.
- The complete feature was subsequently added through PR #114, with the missing solver module, corrected test fixture, demo runner, preregistration, CI execution and archived result. The demo file is present on current master again.
- Communication correction: the cleanup commit message did not explain the missing dependency; the technical reason is now recorded here. No scientific claim follows from the deletion itself.


## Historical record — PR #115 post-merge master push rerun (before PR #116 and PR #118)

- **Documentation HEAD at that historical point:** `ce0a7f789d7ae6e3d106902fe176abbdaeb28634` (PR #116 reconciliation; documentation-only). It was superseded by PR #118 `d75391906a11ea7a607f6fb690bbd10a53ca7436`. The last source-bearing revision remains PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`.
- **Master Python:** [#49061454241](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241) SUCCESS; 164 unittest tests; BitVec audit PASS; r=1/r=2/r=3 elimination stress 10,000 per depth PASS; pytest groups PASS (47 scalar-tensor, 14 GI dimensional, 12 CL-007 one-round, 6 CL-007 two-round); ISR01 trace generated/uploaded.
- **Master CPU:** [#49061453961](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061453961) SUCCESS (Linux/GCC and Windows/MSVC).
- **r=3 T3 search:** UNKNOWN/timeout at 60,012.554 ms; formula SHA `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80`; no collision witness and no UNSAT result.
- **Full 64-round two-state query:** UNKNOWN/timeout at 64,371.706 ms; `complete_domain_query=true`; formula SHA `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`; no injectivity conclusion.
- **Master artifacts:** differential #16654266142 ZIP SHA `991ad7e3410b578f45f035d5d0d67268e79e8c60763d2ae0db89ff9a73532196`; global 64r #16653882382 ZIP SHA `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`; ISR01 #16653408637 ZIP SHA `f6f6c49183694b9a64e322a4bd6fbb96c96acaec13dfdfb812bbfee5fff9a657`. All downloaded ZIP digests matched GitHub. The 64r formula hash matched JSON/manifest; ISR01 8/8 manifest-listed files passed local size/SHA-256 checks; 192 trace records total.
- **Scope:** this push run follows PR #115 and predates the docs-only PR #116 merge. PR #116 did not change source or solver formula. No scientific result is upgraded: r=3 and full fixed-schedule 64-round injectivity remain INCONCLUSIVE / OPEN_NOT_PROVEN.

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


## 2026-12-13 — full master audit after PR #119; mandatory discipline implementation

- **Audited master HEAD:** c376b6f327420306e6da6c3c1db6851db32f7eeb; 641 default-branch commits (verified by seven paginated API pages: six × 100 plus 41).
- **PR graph finding:** PR #116's final commit 62257f6f7bd5... has PR #115 master as its first parent and the PR #116 branch as its second parent. PR #117 was closed unmerged after branch divergence. PR #118 and #119 then performed further documentation synchronization. This confirms branch-stacking and duplicated synchronization risk; it does not by itself establish lost research evidence.
- **PR #119 merge graph:** merge commit c376b6f327420306e6da6c3c1db6851db32f7eeb has two parents (d75391906a11ea7a607f6fb690bbd10a53ca7436 and 9abb8f8ff40db8df33e3178a172d5d2625c30fbb). Although squash was requested, the observed result is a two-parent merge commit. The resulting object, not the requested method, is authoritative.
- **Rebase decision:** GitHub repo setting allow_rebase_merge=false. Do not rebase or rewrite master or any merged PR. For an unmerged feature branch only, update against current master with local rebase or rebuild from fresh master + cherry-pick. No open PRs existed at audit start, so no current branch rebase was required.
- **Latest master validation:** Python run #49064724649 SUCCESS, job #150924244325, 21/21 steps completed; 164 unittest tests PASS; BitVec forward audit PASS; r=1/r=2 forward checks PASS; 10k reconstruction, 10k eliminated-tail and 20k residual checks at each r=1,2,3 PASS; pytest groups 47/14/12/6 PASS. CPU run #49064724577 SUCCESS: Linux/GCC and Windows/MSVC build/smoke PASS.
- **CL-007 outcomes:** r=1/r=2 collision witnesses remain bounded fixed-schedule free-start reduced-round compression results. r=3 T3 query UNKNOWN/timeout 60,012.813 ms (raw formula SHA 31380ddf12616260bf13f44376aa1f66e24738ef4ea5901accfb392b55735456). Full 64-round fixed padded-abc two-state query UNKNOWN/timeout 65,060.890 ms (formula SHA c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa). No full SHA-256 message/digest collision, SHA-256d, Bitcoin or ECDLP result.
- **Artifact integrity:** current differential ZIP #16655631479 SHA-256 495547cf2ec5ae5ee2686988edd2ba3a2a68e75cf8c9bc5c781be213e34f5f3b; current global64 ZIP #16655771059 SHA-256 74db479dda04124212719998981e28b2ebc836dc62ca7515c2fc1cbb585e8953; current ISR01 #16655875671 SHA-256 85792a56cdf87331ff89e34c3c3a4ce449982820268a96032b45d26ff2f92847. Differential and global64 ZIPs downloaded and locally rehashed; global64 formula hash and size match. ISR01 digest is GitHub API/log supplied; no local rehash claimed here.
- **SMT serialization anomaly:** old/new r=3 raw formula hashes differ (17857... vs 31380...), although their alpha-normalized SMT-LIB text is byte-identical. The same pattern appears in r=2 direct/bidirectional controls. This is consistent with Z3 temporary binder alpha-renaming; it is not evidence that the underlying query changed. Raw hashes remain the artifact-integrity identity; an additional canonical formula digest and tests are a separate engineering task.
- **Negative/inconclusive archive:** six run #49064724649 solver subqueries are registered as INCONCLUSIVE, not accepted scientific negative results. Four direct/bidirectional fixed-target controls were not separately preregistered and are disclosed as an exploratory-process gap. Independent review is PENDING.
- **Deleted issue reference:** GitHub API returns HTTP 410 for Issue #75. EFT questions listed there remain unresolved but have no live issue. Issue #67 is closed; its 47-test 0+1-dimensional implementation blocker is fixed, not a proof of the complete spatial field theory.
- **Current ruleset limitation:** active ruleset Elsőtiszt contains only default-branch deletion/creation restrictions; it does not require PRs or status checks. Repository owner and GitHub App are configured as always bypass actors. Branch-protection read returned 403 to the connected integration, and no ruleset mutation action is exposed. Host-level mandatory enforcement therefore remains an administrator action.
- **Governance files added on branch governance/research-discipline-r1: mandatory standard, PR template, validator script, ten unittest checks and GitHub Actions gate. These do not modify any phase lock or create agents.
- **Locks:** SHA-03 LOCKED; ARAKR training LOCKED; final architecture acceptance NOT GRANTED.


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
- The initial Research discipline gate run #49141376600 failed because the PR body still contained one unchecked “CI has completed” checkbox before the remaining workflows finished. This was the first attempt only: after the PR body was corrected, final discipline run #49142465755 completed SUCCESS and PR #120 was merged at `f52f8aaaadf347accbe53578a5ba5ebe491761db`.


## 2026-12-13 — PR #120 merged; post-merge master verification

- **Current master HEAD:** `f52f8aaaadf347accbe53578a5ba5ebe491761db`; PR [#120](https://github.com/NagyLP/ARAKR-RESEARCH/pull/120) merged. PR scope: governance, documentation, validation and CI; no CL-007 source/model or research-phase lock was changed.
- **Latest source-bearing implementation revision:** PR #114, `fba7bb38c50394d6760ba5377a8fc0558107deca`. PR #120's merge commit is a governance/docs revision; it is not a new cryptographic implementation baseline.
- **Post-merge Python CI:** [run #49142546438](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438), job #151170576841 SUCCESS; 174 unittest tests PASS; BitVec forward equivalence PASS at r=1,2,3,64; known-pair checks PASS at r=1,2; elimination stress PASS (10,000 reconstructions, 10,000 eliminated-tail and 20,000 residual checks at each r=1,2,3); pytest groups 47/14/12/6 PASS.
- **Post-merge CPU CI:** [run #49142546419](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546419) SUCCESS; Linux build/smoke and Windows/MSVC build/CLI smoke PASS.
- **CL-007 differential run:** [artifact #16687618511](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438/artifacts/16687618511), r=1 collision witness at 34.889 ms and r=2 witness at 4,775.982 ms; both passed separate Python-round and BitVec forward verification. These are bounded free-start reduced-round compression results for the fixed padded-`abc` schedule only. Four direct/bidirectional fixed-target controls returned UNKNOWN/timeouts; the r=3 T3 query returned UNKNOWN/timeout at 60,012.367 ms (formula SHA-256 `3313f92113876b19c1fbf2cf7eb758a06fe27be3b823c07897bd7036541c4108`).
- **Full 64-round query:** [artifact #16688282042](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438/artifacts/16688282042); UNKNOWN/timeout at 64,552.081 ms; `complete_domain_query=true`; 719,331-byte SMT-LIB formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`. This is one fixed padded-`abc` schedule; it is neither an injectivity proof nor a collision result.
- **ISR01 archive:** [artifact #16687943217](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438/artifacts/16687943217); 192 trace records across three 64-round JSONL traces.
- **Artifact integrity independently checked in this execution:** differential ZIP, 17,382 bytes, SHA-256 `b0c0df721bb0744594fd6c93ac5b56debe7780b504b44a0720b8ec418759d35c`; global64 ZIP, 111,686 bytes, SHA-256 `66589c6ed7f76b3e5986f7531cfe283f7ffb85457fa2f2cc7cf6d50c8d5c23b6`; ISR01 ZIP, 15,751 bytes, SHA-256 `40cfd1204ce36ebe8826acd9f82a39ed71abd27780074b6eacccb4557538a2c5`. Each locally recomputed ZIP digest matches the GitHub Actions artifact API digest. The global64 formula digest matches its JSON/manifest; ISR01 manifest-listed file size/hash checks pass 8/8, and each of the three compression traces has 64 records.
- **Scientific limits:** no full SHA-256 message/digest collision, SHA-256d collision, Bitcoin attack, ECDLP result or general SHA-256 injectivity conclusion follows. r=3 and 64-round outcomes remain INCONCLUSIVE; CL-007 remains OPEN_NOT_PROVEN. Independent mathematical review remains pending.
- **Governance:** SHA-03 LOCKED; ARAKR training LOCKED; no agents activated; final architecture acceptance NOT GRANTED. The new Research discipline workflow passes as a PR check, but the repository ruleset still needs administrator configuration before it becomes a mandatory, non-bypassable host-level gate.


## 2026-12-13 — PR #122 lifecycle governance snapshot

- **Merge commit / master HEAD:** \`c7a65a60cdbafb72116694f86528eacc3d28a3e9\`.
- **Full cycle:** Adat → Mintázat → Modell → Teszt → Kritika → Új Mintázat (újraértelmezés) → Finomítás → Újabb Teszt → Új modell — mandatory in the research discipline standard. Initial differential/reference tests are placed in the first Test stage where applicable; post-refinement tests are separate and use fresh holdout/external evidence where applicable.
- **Process mathematics:** versioned pattern/model/test/critique/refinement operators and invariants are in root README section 1.1 and \`00_COMMAND/RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md\`. This is a process model, not a modification of original GI dynamics.
- **Preregistration and CI:** all new experiments, including exploratory ones, require the canonical template before execution. The CI validator enforces the required fields, graph references, graph edges and negative-results register schema/classifications; scientific truth and statistical independence remain human/research gates.
- **Evidence graph:** \`11_EVIDENCE_GRAPH/\` now carries stable nodes/edges linking CL-022/024 to source/model/implementation/test/run records. Historical original search Run IDs and raw artifact SHA-256 values remain NOT_RECORDED.
- **Negative results:** six old INCONCLUSIVE records preserved; CL-022 and CL-024 added as bounded NR-01 results with REVIEW_PENDING independent review. No full SHA-256/SHA-256d collision or security break is implied. Scalar-tensor R1 is classified as a technical/model-specification defect, not a mathematical negative.
- **CI checks on PR head:** all six workflows SUCCESS. Python #49150532072: 187 unittest tests; targeted pytest groups 47/14/12/6; 10k-per-depth elimination stress PASS at r=1,2,3. Other successful checks: discipline #49150532040, CPU #49150532102, Core #49150532100, CBlockHeader #49150532047, TupleHash #49150532084.
- **CL-007:** r=1/r=2 bounded differential witnesses passed forward checks. r=3 and full fixed-schedule 64-round queries remain UNKNOWN/timeouts; CL-007 OPEN_NOT_PROVEN. Independent mathematical reviews remain pending.
- **Phase locks:** SHA-03 LOCKED; ARAKR training LOCKED; no agents activated; final architecture acceptance NOT GRANTED.
- **Ruleset:** the CI workflow is active and passed as a check, but host-level mandatory/non-bypassable enforcement still requires repository-administrator configuration.

## 2026-12-13 — CL-007 complete 64-round five-minute solver test

- **Experiment ID / preregistration:** ARAKR-CL007-64R-GLOBAL-5MIN-20261213; 05_VALIDATION/CL007_64R_GLOBAL_QUERY_5MIN_PREREGISTRATION_R1.md.
- **Execution:** GitHub Actions Python #49152680714, job #151202939496; branch research/cl007-64r-global-5min-20261213; executed revision 1ea525d3ffd3a69255bc821737410bd9ebaf7aa8, based on master d803b318eacd10134ba70c096198509c62f7df1e. CPU build/smoke #49152680707 also SUCCESS.
- **Query:** complete 512-bit H1/Delta global two-state model, 64 rounds, one fixed full padded-abc schedule, no T3 restriction. Only Z3 timeout changed to 300,000 ms from the 60,000 ms baseline.
- **Result:** UNKNOWN / timeout; 304,267.892 ms wrapper elapsed; timeout_ms=300000; Z3 5.5.0; complete_domain_query=true; no SAT witness and no UNSAT proof. Formula SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa, identical to baseline. CL-007 stays OPEN_NOT_PROVEN.
- **Tests:** 187 unittest tests PASS; BitVec model audit PASS; 10k-per-depth r=1,2,3 elimination stress PASS; focused pytest groups 47/14/12/6 PASS; CPU smoke PASS.
- **Artifact:** #16692358980, 111,689 bytes, ZIP SHA-256 2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4; local ZIP rehash and formula-member rehash matched GitHub/API and JSON/manifest.
- **Status:** added as INCONCLUSIVE_SOLVER_QUERY record CL007-64R-GLOBAL-5MIN-20261213; Evidence Graph TEST/RUN/ARTIFACT links updated. No mathematical claim upgraded.
- **Review:** independent mathematical review of model/encoding remains pending. No broader schedule, SHA-256 digest, SHA-256d, preimage or security-impact conclusion is claimed.
- **Phase locks:** SHA-03 LOCKED; ARAKR training LOCKED; no agents activated; final architecture acceptance NOT GRANTED.
## 2026-12-13 — PR #124 merged; CL-007 five-minute query archived

- **Current master HEAD / merge commit:** 0151f55c979198f5098db796d43a0dcebf289d7f; PR #124 CLOSED / MERGED.
- **PR scope:** complete preregistration and execution report for the five-minute CL-007 full 64-round query; canonical INCONCLUSIVE register entry; Evidence Graph nodes/edges; README, validation index, command log and project state synchronization.
- **Experiment:** ARAKR-CL007-64R-GLOBAL-5MIN-20261213; fixed 64-round padded-abc schedule, full 512-bit H1/Delta domain, no T3 restriction; only Z3 timeout increased from 60,000 to 300,000 ms.
- **Primary execution:** Python Actions #49152680714 SUCCESS; solver result UNKNOWN/timeout after 304267.892 ms wrapper elapsed, timeout_ms=300000, complete_domain_query=true; formula SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa; no SAT witness and no UNSAT proof.
- **Artifact:** #16692358980, 111,689 bytes, ZIP SHA-256 2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4; locally rehashed and matches GitHub. Formula member hash matches JSON/manifest.
- **PR #124 validation:** all six workflows SUCCESS: Research discipline #49154407953; Python #49154407873; CPU #49154407904; CBlockHeader #49154407887; Bitcoin Core v27 #49154407949; TupleHash #49154407866. PR Python validation uses the ordinary 60,000 ms solver timeout.
- **Post-merge verification:** master CPU #49154829496 SUCCESS; master Python #49154829423 SUCCESS. A separate push-triggered branch rerun #49154400895 was still running at this synchronization; it is not the primary recorded experiment and is not substituted for run #49152680714.
- **Scientific classification:** INCONCLUSIVE_SOLVER_QUERY; CL-007 remains OPEN_NOT_PROVEN. This result is for one fixed schedule only and is not a SHA-256/SHA-256d digest collision, preimage or practical security break.
- **Phase locks:** SHA-03 LOCKED; ARAKR training LOCKED; no agents activated; final architecture acceptance NOT GRANTED.

## 2026-12-14 — CL-007 r=3 fixed-target residual and 2-adic branch work

- **Branch:** research/cl007-2adic-residual-r1, based on master 051623a79ebb3a6621a03c86d1e79a69c7aa8318.
- **Preregistration:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214; fixed padded-abc schedule, fixed target C0=C3(H0), known tuple x0=(e,f,g), exact 96-bit free-tuple domain.
- **Model:** existing r=3 elimination reconstructs five output coordinates identically; solver constrains only the remaining three residual words and excludes x0. This is a fixed-target alternate-preimage query, not the general T3 two-state differential query.
- **Implementation:** exact Z3 BitVec reconstruction, SAT witness checks through Python reference, separate Python forward-round implementation and Z3 BitVec model; runner archives formula, result and manifest.
- **2-adic work:** exact scalar congruence solver over Z/(2^n Z); exact solution multiplicity for nonunits; helper counts kernels for an already diagonalized Smith form. General Smith reduction is not implemented.
- **Validation:** deterministic identity tests and exhaustive small-modulus scalar tests are on the branch. CI execution pending; no solver result or test pass is claimed yet.
- **Governance:** no search constraint may be used for pruning until its mathematical statement is independently derived and tested. SHA-03 and ARAKR training remain LOCKED; no agents activated; final architecture not accepted.

## 2026-12-14 — CL-007 fixed-target r=3 residual query executed

- **Branch execution revision:** 77c7e55f7300556355643c221d5d96bd835c2dac; branch research/cl007-2adic-residual-r1.
- **Preregistration:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214; fixed padded-abc schedule; target C0=C3(H0); known free tuple x0 excluded.
- **Preflight:** GitHub Actions run #49190652514 passed 12/12 preflight tests, including symbolic reconstruction vs Python elimination, reduced-residual equivalence, fixed-target known-root check, and scalar 2-adic congruence tests.
- **Solver result:** Z3 5.5.0; timeout 60,000 ms; elapsed 60,004.999 ms; 96 symbolic bits; result UNKNOWN / reason_unknown=timeout. Formula SHA-256 e14c0bace95fbee2b2c1f5e476f0199f163da8d40abd1be3e99f456d9438a67d. No alternate preimage and no UNSAT proof.
- **Artifact:** #16708206428, 2,618 bytes; ZIP SHA-256 62835994f2d1776ae6bff9062af62dee70dfb115295efd1ffe2ba85fb693d779. Downloaded and locally rehashed; digest matches GitHub API. Formula archive 7,173 bytes; its hash matches result and manifest.
- **Canonical disposition:** added to 10_RESEARCH_NEGATIVES/NEGATIVE_RESULTS_REGISTER.csv as INCONCLUSIVE_SOLVER_QUERY / INCONCLUSIVE / REVIEW_PENDING.
- **Scientific interpretation:** the result is for one target, one padded-abc schedule and r=3 only. It is not UNSAT, does not establish target-specific uniqueness, and does not resolve general r=3 injectivity. CL-031 remains OPEN; full CL-007 remains OPEN_NOT_PROVEN.
- **2-adic scalar utility:** preflight tests passed; scalar congruence and supplied Smith-diagonal kernel helper are tested. General Smith normal form and nonlinear SHA lifting remain unimplemented.
- **Next gate:** a materially different exact encoding (for example direct Boolean/CNF carry constraints) needs a separate preregistration. Do not extend timeout alone or add solver pruning constraints derived only from observed patterns.

## 2026-12-14 — SHA-256d hierarchical graph model R1 (branch work)

- Base master at branch creation: 051623a79ebb3a6621a03c86d1e79a69c7aa8318.
- Branch: research/sha256d-graph-model-r1.
- Preregistration: 05_VALIDATION/SHA256D_GRAPH_MODEL_PREREGISTRATION_R1.md; experiment ID ARAKR-SHA256D-GRAPH-MODEL-20261214.
- Added the exact hierarchical SHA-256d DAG specification and local Boolean tensor-factor catalogue.
- Added a standard-library Python graph builder with padding, schedule expansion, per-block compression/round/feed-forward nodes, inner-to-outer digest edge, DAG validation, JSON and DOT serialization.
- Added Genesis known-answer and graph-structure tests; execution remains pending until CI is observed.
- Scope: Genesis 80-byte header; expected 2 inner compression blocks + 1 outer block = 3 compression modules and 192 round nodes. The graph is operation-level, not a full tensor contraction. No cryptanalytic claim.
- Phase locks unchanged: SHA-03 LOCKED; ARAKR training LOCKED; no agents activated; final architecture not accepted.
