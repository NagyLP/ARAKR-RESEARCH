# CL-007 64-Round Global Two-State Query — Execution Report R1

**Record ID:** ARAKR-CL007-64R-GLOBAL-INJECTIVITY-EXEC-R1  
**Preregistration:** [CL007_64R_GLOBAL_QUERY_PREREGISTRATION_R1.md](CL007_64R_GLOBAL_QUERY_PREREGISTRATION_R1.md)  
**Execution date:** 2026-12-13 (UTC; Europe/Budapest local date identical)  
**Source revision:** `fba7bb38c50394d6760ba5377a8fc0558107deca` (PR #114 merge commit)  
**Evidence class:** EXECUTED_TEST / INCONCLUSIVE_SOLVER_RESULT

## 1. Scope executed

The query tested the free-start 64-round SHA-256 compression map for one fixed, complete 64-word padded-`abc` message schedule and the standard SHA-256 round constants.

The complete two-state encoding used 16 unconstrained 32-bit variables: an arbitrary 256-bit state H1 and a nonzero 256-bit difference Delta. H2 was constructed as H1 + Delta modulo 2^32. No T3 restriction or other reduced-round difference restriction was applied.

The collision equation was:

`P64(H1 + Delta; W) - P64(H1; W) = -Delta (mod 2^32)`

The symbolic input width was 512 bits. `complete_domain_query=true` records that the solver assertions at execution matched the builder's original complete-domain assertions.

## 2. Frozen runtime configuration

- GitHub Actions workflow: Python research test suite, run [#49060351343](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343), run number 994.
- Source: `fba7bb38c50394d6760ba5377a8fc0558107deca`.
- Runtime: CPython 3.13.18 on GitHub Actions Ubuntu.
- Solver: Z3 5.5.0 (`z3-solver==5.5.0.0`).
- Configured solver timeout: 60,000 ms.
- The Python unittest discovery step completed **164 tests, OK**.
- The dedicated 64-round query step completed and the archive-upload step succeeded.
- Post-merge CPU build/smoke workflow [#49060351320](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351320) succeeded on Linux/GCC and Windows/MSVC.

A green workflow means the code ran, preserved the solver outcome, and uploaded the archive. It does **not** mean the solver proved injectivity.

## 3. Result

```text
GLOBAL_64R_TWO_STATE_QUERY: status=UNKNOWN
elapsed_ms=65063.122
solver=5.5.0
timeout_ms=60000
complete_domain_query=True
reason_unknown=timeout
```

**Classification: INCONCLUSIVE.** The solver did not return SAT or UNSAT within the configured limit. No collision witness was produced. No injectivity proof was produced. CL-007 remains **OPEN_NOT_PROVEN**.

The runner measures elapsed time around the entire `solve_global_two_state_injectivity_query()` call. That interval includes SMT-LIB serialization, formula-digest computation and the solver check; the 60,000 ms limit is the timeout configured on Z3. Therefore, 65,063.122 ms is the wrapper-call duration, not a pure measurement of solver search time.

## 4. Archived evidence and integrity

- GitHub Actions artifact: [#16653129787](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129787).
- ZIP size: 111,688 bytes.
- GitHub artifact digest: `sha256:26d8774024587b30e0cd79243b96afa919b5c0c0bcc30382a88158a9a1920a16`.
- The downloaded ZIP SHA-256 was recomputed and matched the GitHub digest.
- Archive members: `cl007_global_64r_two_state.json`, `cl007_global_64r_two_state.smt2`, `manifest.json`.
- SMT-LIB formula size: 719,331 bytes.
- Formula SHA-256 recomputed from the archived SMT-LIB: `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- The recomputed formula digest matched both the JSON result and manifest.

## 5. Related r=3 query in the same master run

The same Python run also executed the T3 differential query at r=3 with a 60,000 ms timeout. It returned `UNKNOWN` after 60,013.627 ms (`reason_unknown=timeout`); no r=3 collision witness was produced. Its seven-formula archive is artifact [#16653129589](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129589).

This is distinct from the 10,000-sample r=3 elimination reconstruction/stress tests. Passing reconstruction tests do not establish an r=3 collision or injectivity result.

## 6. Interpretation limits

- This is a complete two-state query only for the one fixed padded-`abc` schedule.
- It is not a proof over all possible message schedules.
- It is not a SHA-256 message/digest collision, SHA-256d collision, Bitcoin transaction collision, ECDLP result, or private-key recovery.
- `UNKNOWN` is neither `UNSAT` nor evidence of injectivity.
- The run does not close CL-007 and does not change the SHA-03 or ARAKR-training governance locks.
- Independent mathematical review of the model, encoding, and interpretation remains pending.

## 7. Next research gate

Preserve this R1 formula and result unchanged. Any next attempt must be a separately identified experiment that changes one documented factor at a time (for example, solver strategy, encoding, or timeout). Before increasing the timeout alone, measure the formula/build cost and define a stop condition. Do not relabel an inconclusive run as a negative or positive mathematical result.


## 8. Related r=3 T3-constrained execution history

The r=3 query is a separate necessary-T3 differential search, not the 64-round global pair query in this report. Its bounded executions were:

| Execution | Result | Elapsed | Formula SHA-256 |
|---|---|---:|---|
| PR #112 head #49058242006 | UNKNOWN / timeout | 60,008.455 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| PR #112 merge master #49058607156 | UNKNOWN / timeout | 60,011.828 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| PR #114 head #49059829595 | UNKNOWN / timeout | 60,175.362 ms | `3313f92113876b19c1fbf2cf7eb758a06fe27be3b823c07897bd7036541c4108` |
| PR #114 merge master #49060351343 | UNKNOWN / timeout | 60,013.627 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |

No r=3 collision witness and no UNSAT result was produced. UNKNOWN is inconclusive. The r=3 query is distinct from the 10,000-sample elimination reconstruction/stress audit, which validates reconstruction identities but does not establish a collision.


## 9. Post-PR #115 master push rerun

After the documentation-only PR #115 merged, master push Python [#49061454241](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241) completed SUCCESS (164 unittest tests); CPU [#49061453961](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061453961) completed SUCCESS on Linux/GCC and Windows/MSVC. The source-bearing implementation baseline remains PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`.

The full 64-round query again returned UNKNOWN/timeout after **64,371.706 ms**, with `complete_domain_query=true` and unchanged formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`. The r=3 T3 query returned UNKNOWN/timeout after **60,012.554 ms**, formula SHA-256 `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80`.

The 64-round archive is artifact [#16653882382](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241/artifacts/16653882382), ZIP SHA-256 `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`; the downloaded ZIP digest and formula hash match GitHub / JSON / manifest. The differential archive is [#16654266142](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241/artifacts/16654266142), ZIP SHA-256 `991ad7e3410b578f45f035d5d0d67268e79e8c60763d2ae0db89ff9a73532196`. ISR01 archive [#16653408637](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241/artifacts/16653408637), ZIP SHA-256 `f6f6c49183694b9a64e322a4bd6fbb96c96acaec13dfdfb812bbfee5fff9a657`; all eight manifest-listed file size/checksum pairs matched locally (192 trace rows).

The same workflow's toy finite-state adapter emits a `GLOBAL INJECTIVITY: NONINJECTIVE` line for its own finite-domain demonstration. This is separate from the dedicated CL-007 64-round QF_BV query, whose result remains UNKNOWN/timeout.
