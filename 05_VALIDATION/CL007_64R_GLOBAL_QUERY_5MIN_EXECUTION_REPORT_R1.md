# CL-007 64-Round Global Two-State Query — 5-Minute Timeout Execution Report R1

**Record ID:** ARAKR-CL007-64R-GLOBAL-5MIN-20261213-EXEC  
**Preregistration:** CL007_64R_GLOBAL_QUERY_5MIN_PREREGISTRATION_R1.md  
**Preregistration ID:** ARAKR-CL007-64R-GLOBAL-5MIN-20261213  
**Execution date:** 2026-12-13 (GitHub Actions UTC; Europe/Budapest local date identical)  
**Source revision executed:** 1ea525d3ffd3a69255bc821737410bd9ebaf7aa8  
**Base master before experiment:** d803b318eacd10134ba70c096198509c62f7df1e  
**Implementation code lineage:** PR #114 source implementation fba7bb38c50394d6760ba5377a8fc0558107deca; the solver model and runner files were not changed for this test.  
**Evidence class:** EXECUTED_TEST / INCONCLUSIVE_SOLVER_RESULT

## 1. Scope executed

The existing complete global two-state 64-round query was repeated for one fixed, full 64-word padded-abc SHA-256 schedule and canonical SHA-256 round constants.

- 64 rounds.
- 512 unconstrained symbolic input bits: arbitrary H1 (8 x 32-bit words) and arbitrary nonzero Delta (8 x 32-bit words).
- H2 = H1 + Delta modulo 2^32.
- No T3 restriction or other reduced-round difference restriction.
- Complete two-state collision equation:
  \[
  P_{64}(H_1+\Delta;W,K)-P_{64}(H_1;W,K)=-\Delta\pmod{2^{32}}.
  \]
- The model, schedule, constants, solver version, and assertions are identical to the 60-second baseline. Only the Z3 timeout was increased from 60,000 ms to exactly 300,000 ms.

## 2. Frozen runtime configuration

- **GitHub Actions workflow:** Python research test suite, run [#49152680714](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714), job #151202939496.
- **Branch:** research/cl007-64r-global-5min-20261213.
- **Executed source revision:** 1ea525d3ffd3a69255bc821737410bd9ebaf7aa8.
- **Interpreter:** CPython 3.13.18.
- **Platform:** Linux-7.0.0-1020-azure-x86_64-with-glibc2.43.
- **Solver:** Z3 5.5.0; package z3-solver==5.5.0.0.
- **Configured solver timeout:** 300,000 ms.
- **Exact executed command:**

  python 04_IMPLEMENTATIONS/Python/cl007_64r_injectivity_demo.py --timeout-ms "300000" --output-dir build/cl007-64r-injectivity --source-revision "$GITHUB_SHA"

- **Preceding controls:** 187 unittest tests PASS; Z3 finite-fiber adapter PASS; CL-007 BitVec model audit PASS; bounded differential/bidirectional stage completed and its artifact uploaded.
- **Full workflow:** SUCCESS. The 10k-per-depth r=1,2,3 elimination audit passed. Focused pytest groups passed: scalar-tensor 47, GI dimensional 14, CL-007 one-round 12, CL-007 two-round 6. CPU build/smoke workflow [#49152680707](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680707) also SUCCESS.

## 3. Solver result

\`\`\`text
GLOBAL_64R_TWO_STATE_QUERY: status=UNKNOWN
elapsed_ms=304267.892
solver=5.5.0
timeout_ms=300000
complete_domain_query=True
reason_unknown=timeout
formula_sha256=c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa
\`\`\`

**Classification: INCONCLUSIVE.** The Z3 solver did not return SAT or UNSAT within the configured five-minute solver limit. No collision witness was produced. No injectivity proof was produced. CL-007 remains OPEN_NOT_PROVEN.

The runner's elapsed timer wraps the complete solve function, including SMT-LIB serialization and formula-digest computation before the solver check. Therefore, 304,267.892 ms is the wrapper-call duration, not a pure measurement of internal search time. The configured Z3 limit itself is exactly 300,000 ms.

## 4. Formula identity and artifact integrity

The formula was not changed by the timeout increase:

- **Formula SHA-256:** c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa.
- **SMT-LIB size:** 719,331 bytes.
- **Recomputed SMT-LIB SHA-256:** c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa — matches both JSON and manifest.
- **JSON SHA-256:** d9d613703254f0373a420a996b694f213f4c6bd1ca495d3500d82ec18c4169d6.
- **Manifest SHA-256:** 72e207acf0264ac075a6af2d9b2b65b860362eab398e8236d695e23134f61dc1.

GitHub Actions artifact [#16692358980](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714/artifacts/16692358980):

- ZIP size: 111,689 bytes.
- GitHub artifact digest: sha256:2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4.
- The ZIP was downloaded and locally rehashed; the computed ZIP SHA-256 matches GitHub's digest.
- Archive members: cl007_global_64r_two_state.smt2, cl007_global_64r_two_state.json, manifest.json.
- The formula member hash was recomputed locally and matches the JSON and manifest.

## 5. Comparison with the 60-second baseline

The prior full-domain run [#49150532072](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532072) returned UNKNOWN/timeout after 65,074.257 ms with the same formula SHA-256. The five-minute run also returned UNKNOWN/timeout and has the identical formula digest.

The increased resource budget did not resolve the solver query. This is an empirical solver outcome, not evidence for injectivity or non-injectivity.

## 6. Interpretation limits and next gate

- The result covers all distinct chaining-state pairs only for this one fixed padded-abc schedule.
- It does not prove injectivity for every SHA-256 message schedule.
- It is not a SHA-256 message/digest collision, SHA-256d collision, preimage, Bitcoin/ECDLP result or practical security break.
- UNKNOWN is neither UNSAT nor evidence of injectivity.
- CL-007 remains OPEN_NOT_PROVEN; independent mathematical review of the model, encoding and interpretation remains pending.
- Do not silently extend the timeout again. A further attempt requires a separate preregistration and a reasoned change to solver strategy, encoding, or another declared factor.


## 7. Relationship to the PR validation rerun

The preregistered five-minute experiment is the dedicated push workflow run #49152680714. The branch-specific workflow condition sets 300,000 ms only for a push event to research/cl007-64r-global-5min-20261213. A pull_request event falls back to the standard 60,000 ms limit. Therefore, any Python workflow rerun triggered by PR #124 validates the branch and repository tests under the normal PR configuration; it is not a second five-minute solver execution and must not replace the registered five-minute run.
