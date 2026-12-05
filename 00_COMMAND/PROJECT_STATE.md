# ARAKR Project State

**Snapshot date:** 2026-12-05 (Europe/Budapest)  
**Governance baseline:** MASTER-R1, 2026-12-04  
**Project lead:** Kapitány  
**Execution role:** Elsőtiszt

## Repository

- Repository: https://github.com/NagyLP/ARAKR-RESEARCH
- Visibility: PUBLIC, explicitly retained by the Kapitány for multi-agent discoverability.
- Default branch: `master`
- Latest master HEAD audited: `265604a3b9a8ca1550179ef069c9339001db9dd2`
- Active trace branch: `research/sha02-roundtrace-r1`
- GitHub integration: read/write permissions confirmed.
- Local native Git transport: BLOCKED by DNS resolution failure in the assistant runtime. GitHub API reads/writes, branch creation, PRs and GitHub Actions checkout work. Do not report a local native `git pull` as completed.

## Merged work

| PR | Scope | Merge SHA |
|---:|---|---|
| #1 | MASTER-R1 bootstrap/governance/indexes | `e2fb0ee567d07c4bfd6436922bd96b75d0f8201b` |
| #2 | GI dimensional/conditional stability and synthetic tests | `10a774d28fd87f4dde929a56b9ed0d1cac22af72` |
| #3 | SHAKE256/TupleHash256 reference and NIST tests | `ebebdcff01482f3707410f04fdd2070b3fb86692` |
| #6 | Status synchronization | `c7793ce4eb0bf7e40ef847ae065e93ac242a66c4` |
| #8 | SHA-02 Python reference | `43377657ca40c621421c562f82166197dc583851` |
| #9 | SHA-02 native CSHA256, source audit and Copilot profile definitions | `21c8e1eede078cef8a4ba66d478b0d26a552ffbf` |
| #10 | Status sync after SHA-02 merge | `e0c0e3e2762559223c242e4d676d239f86309b8f` |
| #11 | CBlockHeader / VectorWriter / GetHash C++ integration harness | `c457c79b2d0a4bf0e807bc6a24b400c4a50a9ed5` |
| #12 | SHA-02 workflow integration job | `265604a3b9a8ca1550179ef069c9339001db9dd2` |

## Research status

| Workstream | Status |
|---|---|
| SHA-02 Bitcoin Core v27.0 source | Pinned at exact commit `d82283950f5ff3b2116e705f931c6e89e5fdd0be` |
| SHA-02 Python reference | EXECUTED; 7/7 tests passed |
| SHA-02 Core CSHA256 harness | EXECUTED; Actions PASS |
| SHA-02 full CBlockHeader::GetHash path | EXECUTED; Actions PASS using real header object and Core serialization |
| SHA-02 C1 from Core internal state | NOT IMPLEMENTED; C1 remains from Python compression reference |
| SHA-02 historic 192-round session record | NOT RECOVERED |
| New SHA-02 192-round trace | EXECUTED_TEST on `research/sha02-roundtrace-r1`; 192 JSONL rows; Actions 30/30 PASS; not yet merged |
| SHA-02 independent review | OPEN / UNASSIGNED; Issue #7 |
| GI original recurrences | Transcribed from MASTER-R1; `gamma(t)`, H9, time-indexing and units unresolved |
| GI dimensional analysis | PRELIMINARY / CONDITIONAL |
| GI full-system stability | NOT PROVEN |
| GI synthetic recurrence probes | 5 tests passed; not independent verification |
| SHAKE256/TupleHash256 | Reference implementation and NIST vectors archived; 10 tests passed |
| AI parameter canonical serialization | NOT SPECIFIED |
| GI-WIDEPIPE-1024 | HYPOTHESIS / NOT SPECIFIED |
| GI-ULTRAPIPE | LONG-TERM CONCEPT / NOT SPECIFIED |
| CPU benchmarks | NOT EXECUTED |
| Independent external reviews | REQUESTED; Issues #4, #5, #7 and #13 unassigned |

## SHA-02 CI evidence

- Core primitive run [#47559633992](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559633992): pinned Core SHA-256 primitive compiled and executed; C2/C3/display hash matched.
- Full header run [#47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243): actual CBlockHeader serialization and `GetHash()` returned expected values and `RESULT=PASS`.
- Integrated workflow run [#47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249): Core C++ primitive, full CBlockHeader integration and Python reference jobs all succeeded.
- New trace suite [#47561716037](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47561716037): 30 tests passed, including trace generation and archive byte identity.

## New SHA-02 192-round trace

- Branch: `research/sha02-roundtrace-r1`.
- Issue: #13.
- Trace path: `07_ARCHIVE/SHA02_192_ROUND_TRACE_2026-12-05.jsonl`.
- 192 records: 64 rounds for first SHA-256 block 0, 64 rounds for first SHA-256 block 1, 64 rounds for second SHA-256 block 0.
- Fields per round: block/stage/index, A–H state before/after, W[t], K[t], T1, T2.
- Size: 61,666 bytes.
- SHA-256: `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`.
- C1/C2/C3/display hash match MASTER-R1.
- C2 and C3 also match Python `hashlib.sha256`.
- Scope: new instrumented trace; not historical-log recovery, not Core-internal instrumentation, and not independent third-party verification.

## Multi-agent capability status

Custom Copilot profiles exist under `.github/agents/` and are merged into master. They are not active agent sessions. GitHub API assignment attempts returned 403; browser connector is disconnected in this session. Work is being separated into dedicated issues/branches with explicit validation. Do not claim external agents have started.

## Phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- Agent activation: no additional sessions verified active.
- Final architecture acceptance: NOT ACCEPTED; Kapitány only.

## Operational rule

Preserve master history. Make development changes on isolated branches, verify GitHub write/read-back, run tests, record commit/run identifiers, and submit pull requests. No direct unreviewed writes to master.
