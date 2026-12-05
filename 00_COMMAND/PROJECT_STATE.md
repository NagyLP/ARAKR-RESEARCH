# ARAKR Project State

**Snapshot date:** 2026-12-05 (Europe/Budapest)  
**Governance baseline:** MASTER-R1, 2026-12-04  
**Project lead:** Kapitány  
**Execution role:** Elsőtiszt

## Repository

- Repository: https://github.com/NagyLP/ARAKR-RESEARCH
- Visibility: PUBLIC, explicitly retained by the Kapitány for multi-agent discoverability.
- Default branch: `master`
- Master HEAD at this snapshot: `ebebdcff01482f3707410f04fdd2070b3fb86692`
- GitHub connector read/write permission: confirmed.
- Local native `git ls-remote` from the assistant's execution container: BLOCKED by DNS resolution failure. GitHub API file reads/writes and GitHub Actions checkout have been successful. Do not describe the local runtime as having completed a native `git pull`.

## Merged project work

| PR | Workstream | Merge commit | Status |
|---|---|---|---|
| #1 | MASTER-R1 bootstrap, governance, directory indexes, GI source transcription | `e2fb0ee567d07c4bfd6436922bd96b75d0f8201b` | MERGED |
| #2 | GI dimensional and conditional stability audit, synthetic recurrence probe | `10a774d28fd87f4dde929a56b9ed0d1cac22af72` | MERGED |
| #3 | SHAKE256 / TupleHash256 reference, NIST test vectors, CI workflow | `ebebdcff01482f3707410f04fdd2070b3fb86692` | MERGED |

## Current research status

| Workstream | Status |
|---|---|
| SHA-02 Bitcoin Core v27.0 source audit | PARTIALLY DOCUMENTED |
| SHA-02 native C++ validation | NOT EXECUTED |
| SHA-02 independent implementation | NOT EXECUTED |
| SHA-02 192-round archive | NOT ARCHIVED |
| Original GI recurrence transcription | RECORDED from MASTER-R1 |
| GI dimensional analysis | PRELIMINARY / CONDITIONAL |
| GI full-system stability | NOT PROVEN |
| GI synthetic recurrence probes | 5 local tests passed; not independent verification |
| SHAKE256 / TupleHash256 Python reference | IMPLEMENTED as research/test code |
| Crypto known-answer validation | 10 tests passed locally and in GitHub Actions |
| Integrated Python CI | 15 tests passed on master commit `ebebdcf...` |
| AI parameter canonical serialization | NOT SPECIFIED |
| GI-WIDEPIPE-1024 | HYPOTHESIS / NOT SPECIFIED |
| GI-ULTRAPIPE | LONG-TERM CONCEPT / NOT SPECIFIED |
| CPU benchmarks | NOT EXECUTED |
| Independent external reviews | REQUESTED; no reviewers assigned yet |

## Crypto implementation correction

The first uploaded Python Keccak revision contained an incorrect 16th round constant. This was detected by fetching the GitHub file back and comparing it with the local source. The remote version failed the SHAKE256 known-answer test, the hashlib comparison, and NIST TupleHash sample #4.

The constant was corrected before PR #3 was merged:
- Corrected source commit: `d69b94b93f132eb40b96e6cd193c20e190e566ad`
- Correct source constant: `0x8000000000008003`
- Incorrect earlier value: `0x8000000080008003`

The corrected GitHub source and tests were fetched back and locally materialized byte-for-byte, matching Git blob identifiers. The corrected source then passed all 10 crypto tests.

## GitHub Actions evidence

- Crypto workflow run: `47558215188` — SUCCESS, 10 tests, commit `d69b94b...`.
- Integrated master workflow run: `47558329217` — SUCCESS, 15 tests, commit `ebebdcf...`.
- The integrated master run executed 5 GI synthetic tests + 10 crypto tests.
- These are executed tests, not independent cryptographic verification.

## Independent review queue

- Issue #4: Keccak-f[1600], SHAKE256, TupleHash256 independent audit — OPEN / UNASSIGNED.
- Issue #5: GI recurrence and conditional stability mathematical review — OPEN / UNASSIGNED.

No additional AI agents are claimed as created or active. The issues are public review work packets for external human or AI collaborators. Agent activation and reviewer identity must be recorded only after an actual connection/assignment is observed.

## Phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent activation: no additional agents activated in this snapshot.
- Final architecture: NOT ACCEPTED; acceptance reserved to Kapitány.

## Next work

1. Obtain independent review results for issues #4 and #5.
2. Recover the authoritative `gamma(t)` definition and `H9` meaning.
3. Close the GI model's state/time/unit definitions before deriving a full Jacobian.
4. Define canonical GI-state serialization before finalizing digest schema.
5. Start SHA-02 native C++ validation at the pinned Bitcoin Core commit.
6. Build a genuinely independent crypto implementation path for SHAKE256/TupleHash validation.
