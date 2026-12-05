# ARAKR Research Status

**Governance baseline:** MASTER-R1, 2026-12-04  
**Audit snapshot:** 2026-12-05 (Europe/Budapest)  
**Repository:** [NagyLP/ARAKR-RESEARCH](https://github.com/NagyLP/ARAKR-RESEARCH) — PUBLIC by Kapitány instruction  
**Default branch:** `master`  
**Latest master HEAD audited:** `265604a3b9a8ca1550179ef069c9339001db9dd2`  
**Active SHA-02 trace branch:** `research/sha02-roundtrace-r1`

## Merged work

| PR | Workstream | Merge commit | Status |
|---:|---|---|---|
| #1 | MASTER-R1 bootstrap, governance and directory indexes | `e2fb0ee567d07c4bfd6436922bd96b75d0f8201b` | MERGED |
| #2 | GI dimensional/conditional stability audit and synthetic probes | `10a774d28fd87f4dde929a56b9ed0d1cac22af72` | MERGED |
| #3 | SHAKE256 / TupleHash256 reference, NIST vectors and CI | `ebebdcff01482f3707410f04fdd2070b3fb86692` | MERGED |
| #6 | Status synchronization and test provenance | `c7793ce4eb0bf7e40ef847ae065e93ac242a66c4` | MERGED |
| #8 | SHA-02 Python Genesis reference | `43377657ca40c621421c562f82166197dc583851` | MERGED |
| #9 | SHA-02 Core CSHA256 harness, source audit and Copilot profile definitions | `21c8e1eede078cef8a4ba66d478b0d26a552ffbf` | MERGED |
| #10 | Post-SHA-02 status synchronization | `e0c0e3e2762559223c242e4d676d239f86309b8f` | MERGED |
| #11 | Actual CBlockHeader / VectorWriter integration harness | `c457c79b2d0a4bf0e807bc6a24b400c4a50a9ed5` | MERGED |
| #12 | SHA-02 CI job for full CBlockHeader::GetHash integration | `265604a3b9a8ca1550179ef069c9339001db9dd2` | MERGED |

## Workstream status

| Priority | Workstream | Current status |
|---|---|---|
| P0 | Repository infrastructure | Public repository and GitHub API read/write established. Work is isolated on branches and pull requests; local native Git transport is DNS-blocked in the assistant runtime. |
| P1 | GI original model | MASTER-R1 equations and E/I/D recurrences transcribed. Full `gamma(t)`, `H9`, time-indexing, units and state closure remain unresolved. |
| P1 | GI stability | Preliminary dimensional and conditional stability analysis archived. Full-system Jacobian and stability NOT established. Five synthetic tests passed; not independent verification. |
| P2 | SHA-02 source audit | Bitcoin Core v27.0 exact commit pinned and source path reviewed. |
| P2 | SHA-02 native CSHA256 | EXECUTED_TEST; Core CSHA256 harness passed against Genesis data. |
| P2 | SHA-02 full CBlockHeader::GetHash | EXECUTED_TEST; actual CBlockHeader object, Core VectorWriter serialization and GetHash passed in Actions. |
| P2 | SHA-02 C1/C2/C3 | C1 remains from the Python compression reference; C2/C3 and display hash were matched by Core native harnesses. The new trace records the 3-block 192-round path. |
| P2 | SHA-02 192-round trace | New deterministic 192-row JSONL trace and generator committed on `research/sha02-roundtrace-r1`; 30-test CI PASS. Not yet merged. Not historical log recovery or independent verification. |
| P2 | SHA-02 historical 192-round record | Original historical execution record NOT RECOVERED. Do not conflate it with the new trace. |
| P2 | SHA-02 independent review | OPEN / UNASSIGNED; Issue #7. |
| P2 | SHAKE256 / TupleHash256 | Reference code and NIST sample tests archived; 10 crypto tests passed. Python implementation is research code, not production/constant-time crypto. |
| P3 | AI model parameters | Requirements documented; canonical tensor/metadata serialization not implemented. |
| P4 | GI Wide-Pipe | 2048-bit-state / 1024-bit-output target remains a hypothesis; no full construction or security proof. |
| P4 | GI UltraPipe | Long-term concept only; not specified. |
| P5 | Benchmarks | No CPU benchmark has been run. |

## SHA-02 execution evidence

### Native primitive harness

GitHub Actions run [#47559633992](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47559633992) SUCCESS:
- exact Bitcoin Core source commit checked: `d82283950f5ff3b2116e705f931c6e89e5fdd0be`;
- Core `src/crypto/sha256.cpp` compiled and executed in portable standard mode;
- C2, C3, displayed Genesis hash and chunked Write matched;
- native harness output: `RESULT=PASS`;
- Python SHA-02 companion tests: 7/7 passed.

### Full CBlockHeader integration

- PR #11 merged the actual C++ harness using `CBlockHeader`, `VectorWriter`, `Serialize()`, and `CBlockHeader::GetHash()`.
- PR #12 added the integration job to the SHA-02 workflow and was merged at 2026-12-05 19:40:33Z.
- Actions run [#47560825243](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825243): `cblockheader-integration` SUCCESS.
- Actions run [#47560825249](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47560825249): `bitcoin-core-cpp`, `cblockheader-integration`, and `python-reference` all SUCCESS.
- The full integration log records the pinned Bitcoin Core commit, 80 serialized bytes, expected raw C3, expected displayed Genesis hash, and `RESULT=PASS`.
- Compiler: GCC 15.2.0; runner: Linux x86_64.
- Scope limit: C1 is still not extracted from Bitcoin Core's private internal SHA-256 state. The trace below provides a separate instrumented round-by-round record.

### New 192-round trace branch

- Branch: `research/sha02-roundtrace-r1`.
- Issue: [#13 — SHA-02 192-round trace archive](https://github.com/NagyLP/ARAKR-RESEARCH/issues/13).
- Archive: `07_ARCHIVE/SHA02_192_ROUND_TRACE_2026-12-05.jsonl`.
- Record count: 192 = 3 × 64.
- Trace SHA-256: `74f2a74bbc4b00143f3b5c734596ddbafa6a248fe32df2baec21cdeda81f8739`.
- File size: 61,666 bytes.
- Actions run [#47561716037](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47561716037): 30 tests, `OK`. The suite covers the original crypto/GI/SHA-02 tests plus trace grouping, transition continuity, checkpoints, padding, checksum, archive identity and CLI regeneration.
- Status: EXECUTED_TEST on the feature branch; pull request not yet opened at this snapshot.
- This is a new, reproducible Python trace, not recovery of a previously missing historical run and not independent third-party verification.

## Crypto integrity correction

The earlier Keccak Python upload contained an incorrect 16th round constant. A read-back comparison found and corrected it:
- corrected value: `0x8000000000008003`;
- earlier incorrect value: `0x8000000080008003`;
- correction commit: `d69b94b93f132eb40b96e6cd193c20e190e566ad`.
The correction history remains preserved in the crypto report.

## Parallel reviews and agent activation

Open review packets:
- Issue #4: independent Keccak/SHAKE256/TupleHash review — OPEN / UNASSIGNED.
- Issue #5: independent GI mathematical review — OPEN / UNASSIGNED.
- Issue #7: SHA-02 source audit — OPEN / UNASSIGNED.
- Issue #13: 192-round trace/archive review — OPEN / UNASSIGNED.

Four GitHub Copilot custom profile files are merged into master via PR #9. They are profile definitions, not active sessions. An API attempt to assign Copilot failed with 403; the browser connector is not connected in this session. No external agent session is claimed active. Parallel work is currently organized through separate issue/branch workstreams and distinct validation paths.

## Phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent activation: no additional agent sessions verified active; the Kapitány's authorization does not override unavailable activation tooling.
- Final architecture acceptance: NOT ACCEPTED; reserved to the Kapitány.

## Next technical priorities

1. Review and merge the new SHA-02 192-round trace PR after source review.
2. Recover the authoritative original `gamma(t)` definition and `H9` meaning; no reconstruction by guesswork.
3. Define GI state/time/unit closure before deriving the coupled Jacobian.
4. Freeze canonical GI-state serialization before digest-schema implementation.
5. Obtain separate independent reviews for SHA-02, GI and SHAKE/TupleHash.
6. Begin AI checkpoint/tensor serialization requirements and test vectors.
