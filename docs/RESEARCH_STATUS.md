# ARAKR Research Status

**Governance baseline:** MASTER-R1, 2026-12-04  
**Audit snapshot:** 2026-12-05 (Europe/Budapest)  
**Repository:** [NagyLP/ARAKR-RESEARCH](https://github.com/NagyLP/ARAKR-RESEARCH) — PUBLIC by Kapitány instruction  
**Default branch:** `master`  
**Master HEAD:** `ebebdcff01482f3707410f04fdd2070b3fb86692`

## Merged work

- [PR #1 — bootstrap and governance](https://github.com/NagyLP/ARAKR-RESEARCH/pull/1): MERGED.
- [PR #2 — GI stability audit](https://github.com/NagyLP/ARAKR-RESEARCH/pull/2): MERGED.
- [PR #3 — SHAKE256 / TupleHash256 research](https://github.com/NagyLP/ARAKR-RESEARCH/pull/3): MERGED.

## Workstream status

| Priority | Workstream | Current status |
|---|---|---|
| P0 | Repository infrastructure | Initial governance, archive, directory indexes, two research branches and Python CI are in master. Public access confirmed; access by each external agent must be separately tested. |
| P1 | GI original model | MASTER-R1 E/I/D recurrences transcribed. gamma(t), H9, time indexing, units, and full state closure remain open. |
| P1 | GI stability | Preliminary dimensional and conditional analysis documented. Full-system Jacobian and stability are NOT established. Five synthetic tests passed locally and in integrated CI. |
| P2 | SHA-02 Bitcoin Core v27.0 | Immutable Genesis constants archived. Native C++ validation, independent implementation, and 192-round record remain pending. |
| P2 | GI-SHA-1024 | SHAKE256 / TupleHash256 reference code and NIST sample test archived. Ten crypto tests passed; 1024-bit output length is not 1024-bit or 512-bit collision security. |
| P3 | AI model parameters | Research requirements documented; canonical tensor/metadata serialization not implemented. |
| P4 | GI Wide-Pipe | 2048-bit-state / 1024-bit-output target remains a hypothesis; no full construction or security proof. |
| P4 | GI UltraPipe | Long-term concept only; not specified. |
| P5 | Benchmarks | No CPU benchmark has been run. |

## Test evidence

- GitHub Actions run [#47558215188](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558215188): 10 crypto tests passed on corrected crypto branch commit `d69b94b...`.
- GitHub Actions run [#47558329217](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47558329217): 15 tests passed on master commit `ebebdcf...` (10 crypto + 5 GI synthetic).
- Local integrated test run: 15/15 passed using files fetched from GitHub and checked against the GitHub blob identifiers.
- These results are EXECUTED_TEST. They are not INDEPENDENTLY_VERIFIED.

## Integrity correction

A GitHub read-back comparison found that an earlier uploaded Keccak source used the wrong 16th round constant. The source was corrected before PR #3 was merged. The corrected constant is `0x8000000000008003`; the earlier incorrect value was `0x8000000080008003`. The crypto report preserves the failure/correction history.

## Independent review

- [Issue #4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4): independent Keccak/SHAKE256/TupleHash256 review — OPEN / UNASSIGNED.
- [Issue #5](https://github.com/NagyLP/ARAKR-RESEARCH/issues/5): independent GI mathematical review — OPEN / UNASSIGNED.

These are review work packets, not proof that external agents have started. No additional agent is recorded as active.

## Phase locks

- SHA-03: LOCKED.
- ARAKR training: LOCKED.
- New agent activation: explicit Kapitány authorization required.
- Final architecture acceptance: Kapitány only.

## Next technical priorities

1. Independent reviews of the two merged research streams.
2. Recover gamma(t) and H9 from the authoritative historical GI source.
3. Complete dimensional and state/time definitions, then derive the coupled GI Jacobian.
4. Define and freeze canonical GI record serialization.
5. Begin SHA-02 native C++ validation using the exact Bitcoin Core v27.0 commit.
6. Produce a genuinely independent SHAKE256/TupleHash implementation comparison.
