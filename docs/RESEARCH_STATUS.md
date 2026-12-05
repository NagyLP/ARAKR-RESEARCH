# ARAKR Research Status

**Governance baseline:** MASTER-R1, 2026-12-04  
**Audit snapshot:** 2026-12-05 (Europe/Budapest)  
**Repository:** [NagyLP/ARAKR-RESEARCH](https://github.com/NagyLP/ARAKR-RESEARCH) — PUBLIC by Kapitány instruction  
**Default branch:** `master`  
**Master HEAD:** `21c8e1eede078cef8a4ba66d478b0d26a552ffbf`

## Merged work

- [PR #1 — bootstrap and governance](https://github.com/NagyLP/ARAKR-RESEARCH/pull/1): MERGED.
- [PR #2 — GI stability audit](https://github.com/NagyLP/ARAKR-RESEARCH/pull/2): MERGED.
- [PR #3 — SHAKE256 / TupleHash256 research](https://github.com/NagyLP/ARAKR-RESEARCH/pull/3): MERGED.
- [PR #6 — status synchronization](https://github.com/NagyLP/ARAKR-RESEARCH/pull/6): MERGED.
- [PR #8 — SHA-02 Python Genesis reference](https://github.com/NagyLP/ARAKR-RESEARCH/pull/8): MERGED.
- [PR #9 — SHA-02 native C++ harness, source audit and Copilot profile definitions](https://github.com/NagyLP/ARAKR-RESEARCH/pull/9): MERGED.

## Workstream status

| Priority | Workstream | Current status |
|---|---|---|
| P0 | Repository infrastructure | Public repository, GitHub API read/write, branch/PR workflow and reproducible Python CI established. |
| P1 | GI original model | MASTER-R1 E/I/D recurrences transcribed. gamma(t), H9, time indexing, units, and full state closure remain open. |
| P1 | GI stability | Preliminary dimensional and conditional analysis documented. Full-system Jacobian and stability NOT established. Five synthetic tests passed locally and in CI. |
| P2 | SHA-02 Bitcoin Core v27.0 | Exact source commit audited. Native Core CSHA256 harness executed successfully in Actions against a manually serialized 80-byte Genesis header. Full CBlockHeader integration remains pending. |
| P2 | SHA-02 C1/C2/C3 | C1 from Python compression reference; C2/C3 and displayed hash reproduced by native Core CSHA256. All MASTER-R1 constants match. |
| P2 | SHA-02 history | 192-round archive NOT ARCHIVED; independent review Issue #7 OPEN / UNASSIGNED. |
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

This verifies the Core SHA-256 primitive against a pre-serialized header buffer; it does not yet execute the complete `CBlockHeader::GetHash()` class/serialization route. C1 remains computed by the Python compression reference. The 192-round archive is missing.

## Other test evidence

- [Crypto Actions run #47558215188](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558215188): 10 tests passed.
- [Integrated master run #47558329217](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558329217): 15 tests passed (10 crypto + 5 GI synthetic).
- These are EXECUTED_TEST results, not INDEPENDENTLY_VERIFIED results.

## Integrity correction

A GitHub read-back comparison found an incorrect 16th Keccak round constant in an earlier uploaded revision. The correction commit is `d69b94b93f132eb40b96e6cd193c20e190e566ad`. Correct value: `0x8000000000008003`; incorrect earlier value: `0x8000000080008003`. The crypto report preserves the discrepancy and correction history.

## Parallel review and Copilot profiles

- [Issue #4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4): independent cryptography review — OPEN / UNASSIGNED.
- [Issue #5](https://github.com/NagyLP/ARAKR-RESEARCH/issues/5): independent GI mathematical review — OPEN / UNASSIGNED.
- [Issue #7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7): SHA-02 source audit — OPEN / UNASSIGNED.
- Four GitHub Copilot custom-agent profiles are merged into `master` through PR #9. They are profile definitions, not active sessions.
- The API attempt to assign Copilot to Issue #7 did not persist. No agent is reported active.
- The Kapitány can select Copilot and the corresponding profile via the issue's Assignees UI, subject to Copilot plan and repository policy.

## Phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent activation: explicit Kapitány authorization required.
- Final architecture acceptance: Kapitány only.

## Next technical priorities

1. Add the complete `CBlockHeader::GetHash()` integration test.
2. Recover the 192-round SHA-02 record from authoritative evidence or a defined instrumentation protocol.
3. Activate specialist Copilot profiles through issue assignment if explicitly authorized by the Kapitány.
4. Obtain independent reviews for SHA-02, GI and SHAKE/TupleHash.
5. Recover gamma(t) and H9 from the authoritative historical GI source.
6. Close GI dimensional and state/time definitions, then derive the coupled GI Jacobian.
7. Freeze canonical GI-state serialization before digest-schema implementation.
