# ARAKR Project State

**Snapshot date:** 2026-12-05 (Europe/Budapest)  
**Governance baseline:** MASTER-R1, 2026-12-04  
**Project lead:** Kapitány  
**Execution role:** Elsőtiszt

## Repository

- Repository: https://github.com/NagyLP/ARAKR-RESEARCH
- Visibility: PUBLIC, explicitly retained by the Kapitány for multi-agent discoverability.
- Default branch: `master`
- Master HEAD at this snapshot: `21c8e1eede078cef8a4ba66d478b0d26a552ffbf`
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

## Current research status

| Workstream | Status |
|---|---|
| SHA-02 Bitcoin Core v27.0 source audit | PINNED source traced at exact commit; source report prepared |
| SHA-02 Python reference | EXECUTED; 7/7 tests passed locally and in GitHub Actions |
| SHA-02 native C++ CSHA256 harness | EXECUTED; compile and run SUCCESS in GitHub Actions |
| SHA-02 full CBlockHeader::GetHash integration | NOT YET EXECUTED; harness consumes manually serialized 80-byte header |
| SHA-02 C1 from native Core internal state | NOT IMPLEMENTED; C1 remains from Python compression reference |
| SHA-02 192-round archive | NOT ARCHIVED |
| SHA-02 independent source/implementation review | OPEN / UNASSIGNED (Issue #7) |
| Original GI recurrence transcription | RECORDED from MASTER-R1 |
| GI dimensional analysis | PRELIMINARY / CONDITIONAL |
| GI full-system stability | NOT PROVEN |
| GI synthetic recurrence probes | 5 tests passed; not independent verification |
| SHAKE256 / TupleHash256 Python reference | IMPLEMENTED as research/test code |
| Crypto known-answer validation | 10 tests passed locally and in GitHub Actions |
| AI parameter canonical serialization | NOT SPECIFIED |
| GI-WIDEPIPE-1024 | HYPOTHESIS / NOT SPECIFIED |
| GI-ULTRAPIPE | LONG-TERM CONCEPT / NOT SPECIFIED |
| CPU benchmarks | NOT EXECUTED |
| Independent external reviews | REQUESTED; Issues #4, #5 and #7 remain unassigned |

## SHA-02 native execution evidence

GitHub Actions run [#47559633992](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559633992) completed successfully.

- Bitcoin Core checkout was verified against `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.
- Core `src/crypto/sha256.cpp` was compiled into a C++ harness with `DISABLE_OPTIMIZED_SHA256`.
- `SHA256AutoDetect()` invoked Core's internal SHA-256 self-test.
- Native C++ output matched C2, C3 and the displayed Genesis hash.
- Four-piece chunked `Write()` produced the same first digest as one-shot input.
- Runner: Linux x86_64, kernel `7.0.0-1020-azure`.
- Compiler: GCC 15.2.0.
- Python reference job: Python 3.14.4, 7 tests passed.
- Native C++ output ended with `RESULT=PASS`.

Limits: the harness hashes a manually serialized 80-byte header through Core `CSHA256`; it does not instantiate the full `CBlockHeader::GetHash()` / `HashWriter` serialization stack. C1 is obtained from the Python SHA-256 compression reference, not Core's private internal state. No 192-round archive or independent verification is claimed.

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

## Next work

1. Add full `CBlockHeader::GetHash()` integration test if build dependencies can be pinned reliably.
2. Recover or reconstruct the 192-round record only from authoritative evidence and an explicit instrumentation protocol.
3. Activate the specialist Copilot profiles through GitHub issue assignment, if the Kapitány authorizes their use and the plan/repository settings permit it.
4. Obtain independent review results for issues #4, #5 and #7.
5. Recover the authoritative `gamma(t)` definition and `H9` meaning.
6. Close GI state/time/unit definitions before deriving a full Jacobian.
7. Define canonical GI-state serialization before finalizing digest schema.
