# CL-007 64-Round Global Two-State Query — Execution Report R1

**Record ID:** ARAKR-CL007-64R-GLOBAL-INJECTIVITY-EXEC-R1  
**Preregistration:** [CL007_64R_GLOBAL_QUERY_PREREGISTRATION_R1.md](CL007_64R_GLOBAL_QUERY_PREREGISTRATION_R1.md)  
**Execution date:** 2026-12-13 (UTC; Europe/Budapest local date identical)  
**Source revision:** `fba7bb38c50394d6760ba5377a8fc0558107deca` (PR #114 merge commit; last source-bearing revision)  
**Latest documentation / verification snapshot:** `f52f8aaaadf347accbe53578a5ba5ebe491761db` (PR #120 merge; governance/documentation/CI; post-merge master verification)  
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


## 8. Post-PR #115 master push rerun

The source-bearing baseline remained PR #114 commit `fba7bb38c50394d6760ba5377a8fc0558107deca`; the tested push was triggered from documentation commit `3fd59f6940c1ee1a4be47fd7a9f9963e883e8a9a`. PR #116 subsequently reconciled documentation only, producing current docs HEAD `ce0a7f789d7ae6e3d106902fe176abbdaeb28634`.

- Python [#49061454241](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241) SUCCESS (164 unittest tests; BitVec audit and all targeted suites PASS).
- CPU [#49061453961](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061453961) SUCCESS (Linux/GCC and Windows/MSVC).
- Dedicated full 64-round query: UNKNOWN/timeout 64,371.706 ms, `complete_domain_query=true`, Z3 5.5.0, formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- Related r=3 T3 query: UNKNOWN/timeout 60,012.554 ms, formula SHA-256 `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80`.
- Global 64r artifact [#16653882382](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241/artifacts/16653882382), ZIP SHA-256 `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`; downloaded ZIP SHA matched GitHub and formula hash matched JSON/manifest.
- The same workflow's toy finite-state adapter reports a `GLOBAL INJECTIVITY: NONINJECTIVE` line for its own finite-domain demonstration. This is not the CL-007 64-round query; the dedicated global query is UNKNOWN as above.


## 9. Post-PR #118 master push rerun

The dedicated full 64-round query was rerun on the post-PR #118 master snapshot.
The implementation baseline remains PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`;
the workflow checkout/source revision was documentation commit
`d75391906a11ea7a607f6fb690bbd10a53ca7436`.

- Python Actions [#49063317620](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317620): SUCCESS; 164 unittest tests; the dedicated global query and archive upload completed.
- Runtime: CPython 3.13.18; Z3 5.5.0; configured timeout 60,000 ms.
- Result:
  ```text
  GLOBAL_64R_TWO_STATE_QUERY: status=UNKNOWN
  elapsed_ms=64861.136
  solver=5.5.0
  timeout_ms=60000
  complete_domain_query=True
  reason_unknown=timeout
  formula_sha256=c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa
  ```
- The query still has 512 symbolic input bits (H1 and unrestricted nonzero Delta), no T3 restriction, and one fixed complete padded-abc W/K schedule.
- No SAT witness and no UNSAT result were produced. The result remains INCONCLUSIVE; fixed-schedule 64-round injectivity remains OPEN_NOT_PROVEN.
- Uploaded archive #16655335732, 111,686 bytes; GitHub artifact API digest: `sha256:59cd67324cbee79b3b3a520d4a71bcbf8816be76c341696a9467dbf210bf24af`. This is the service-reported artifact digest; no independent local ZIP rehash is claimed in this report.
- Related CPU workflow [#49063317588](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317588) passed Linux/GCC and Windows/MSVC.

The same Python run emits a `GLOBAL INJECTIVITY: NONINJECTIVE` line from the separate
finite-state toy adapter demonstration. That finite toy-domain result is not the CL-007
64-round SHA-256 query.


## 10. Post-PR #119 master execution — 2026-12-13

- **Master source revision executed:** c376b6f327420306e6da6c3c1db6851db32f7eeb. The CL-007 implementation code remains the source-bearing PR #114 revision fba7bb38c50394d6760ba5377a8fc0558107deca; this later master revision changed documentation only.
- **Python workflow:** #49064724649 SUCCESS; job #150924244325; 164 unittest tests PASS; Z3 finite-fiber adapter checks and UNKNOWN-state guards PASS; BitVec forward audit PASS; 10k elimination stress at r=1,2,3 PASS; pytest groups 47/14/12/6 PASS.
- **CPU workflow:** #49064724577 SUCCESS; Linux/GCC and Windows/MSVC build/smoke.
- **r=3 T3 differential query:** UNKNOWN/timeout, elapsed 60,012.813 ms, Z3 5.5.0, formula raw SHA-256 31380ddf12616260bf13f44376aa1f66e24738ef4ea5901accfb392b55735456; no witness and no UNSAT.
- **Full 64-round two-state query:** UNKNOWN/timeout, elapsed 65,060.890 ms, Z3 5.5.0, complete_domain_query=true, formula SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa; no collision witness and no injectivity proof.
- **r=1/r=2 differential witnesses:** r=1 elapsed 36.720 ms, raw formula SHA dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66; r=2 elapsed 638.716 ms, raw formula SHA bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea. Both witness pairs passed the separate Python round implementation and exact 32-bit BitVec forward model.
- **Other controls:** direct fixed-target r=1 UNKNOWN after 10,007.846 ms (formula SHA 0c15f6f172b2bcd61efacfafb4912b1fd40a6ebaffaa8ef5b3e08995a6b484b7); bidirectional r=1 midpoint m0 UNKNOWN after 10,002.958 ms (SHA 5992d3aee5bea20d6b42ac767f40f171aabd4e8cba1bb188a50d01dd086dc8a6); direct r=2 UNKNOWN after 10,034.083 ms (SHA 9eff18455ae87fa60c46aa7b0322acbc3f3552280180821ff83b3a8679c4059b); bidirectional r=2 midpoint m1 UNKNOWN after 10,003.675 ms (SHA 9ea14cf33dca4c8441c5ada871f684d8f93dda15d7327c93832898668814180e). These are inconclusive controls, not UNSAT outcomes.
- **Artifact integrity:** differential archive #16655631479, 17,393 bytes, SHA-256 495547cf2ec5ae5ee2686988edd2ba3a2a68e75cf8c9bc5c781be213e34f5f3b; global64 archive #16655771059, 111,687 bytes, SHA-256 74db479dda04124212719998981e28b2ebc836dc62ca7515c2fc1cbb585e8953; ISR01 archive #16655875671, 15,751 bytes, SHA-256 85792a56cdf87331ff89e34c3c3a4ce449982820268a96032b45d26ff2f92847. Differential and global64 ZIPs were downloaded and locally rehashed; their digests match GitHub. ISR01 digest is API/log supplied here; no local rehash is claimed.
- **Global64 formula integrity:** SMT-LIB member is 719,331 bytes; its SHA-256 matches the JSON/manifest value c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa.
- **Raw formula hash nondeterminism audit:** comparing the current differential artifact with the prior master artifact shows that the r=3 raw formula SHA changed from 17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80 to 31380ddf12616260bf13f44376aa1f66e24738ef4ea5901accfb392b55735456; r=2 direct and bidirectional raw hashes changed as well. A local alpha-normalization pass that assigns a unique canonical name to each distinct temporary ?xNNN binder in first-appearance order produced byte-identical normalized formula text across the compared runs. Canonical normalized SHA-256 values: r=3 4a4141fc930e85d81be4308c21a7a215ba77a2da9ec70745bae924f86864ef4b; r=2 direct 6a040a1677629630d2c14e3eabd9d707e574d96ecd705282c121474f09ebfc06; r=2 bidirectional 994ad761909cf2ad4e12a8ad90185c27b592219d5be3a48624796b03325c9a27. This indicates serializer alpha-renaming in the textual SMT-LIB, not a demonstrated change in the encoded constraints. It is not a proof of model correctness. Raw artifact hashes remain unchanged as byte-integrity identifiers. A stable canonical-hash field and regression test remain a separate code fix.
- **Classification:** all UNKNOWN queries above are INCONCLUSIVE. r=1/r=2 collision witnesses remain bounded reduced-round free-start compression results; no full SHA-256 message/digest collision, SHA-256d collision, Bitcoin transaction collision, ECDLP or private-key result follows. CL-007 remains OPEN_NOT_PROVEN.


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



## 11. Post-PR #120 master execution — 2026-12-13

- **Master revision executed:** `f52f8aaaadf347accbe53578a5ba5ebe491761db`. The source-bearing CL-007 implementation remains PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`; PR #120 changed governance, documentation and CI, not the compression equations or solver implementation.
- **Python workflow:** [#49142546438](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438) SUCCESS; job #151170576841; 174 unittest tests PASS. BitVec forward equivalence PASS for r=1,2,3,64; known-pair checks PASS for r=1,2. Elimination stress PASS at r=1,2,3 (10,000 reconstructions, 10,000 eliminated-tail checks and 20,000 residual checks per depth). Pytest groups PASS: scalar-tensor 47, GI dimensional 14, CL-007 one-round 12, CL-007 two-round 6.
- **CPU workflow:** [#49142546419](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546419) SUCCESS; Linux build/smoke and Windows/MSVC compile/CLI smoke PASS.
- **Differential results:** artifact [#16687618511](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438/artifacts/16687618511). r=1 returned `DIFFERENTIAL_COLLISION_FOUND` at 34.889 ms (formula SHA-256 `dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66`); r=2 returned `DIFFERENTIAL_COLLISION_FOUND` at 4,775.982 ms (formula SHA-256 `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`). Both candidate pairs passed the separate Python round implementation and the BitVec forward model. They are bounded free-start reduced-round compression results for one fixed padded-`abc` schedule.
- **Fixed-target controls:** direct r=1 UNKNOWN/timeout 10,002.110 ms; bidirectional r=1 midpoint m0 UNKNOWN/timeout 10,008.509 ms; direct r=2 UNKNOWN/timeout 10,004.146 ms; bidirectional r=2 midpoint m1 UNKNOWN/timeout 10,003.043 ms. None is UNSAT.
- **r=3 T3 query:** UNKNOWN/timeout at 60,012.367 ms; raw formula SHA-256 `3313f92113876b19c1fbf2cf7eb758a06fe27be3b823c07897bd7036541c4108`; no witness and no UNSAT.
- **Full 64-round two-state query:** artifact [#16688282042](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438/artifacts/16688282042); UNKNOWN/timeout at 64,552.081 ms; `complete_domain_query=true`; formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`. This query covers all distinct state pairs for this one fixed schedule, conditional on model/solver correctness; UNKNOWN provides neither collision nor injectivity proof.
- **ISR01 archive:** [#16687943217](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438/artifacts/16687943217); three 64-record compression traces (192 records total).
- **Artifact verification:** local ZIP hashes were recomputed and matched GitHub's artifact API: differential, 17,382 bytes, `b0c0df721bb0744594fd6c93ac5b56debe7780b504b44a0720b8ec418759d35c`; global64, 111,686 bytes, `66589c6ed7f76b3e5986f7531cfe283f7ffb85457fa2f2cc7cf6d50c8d5c23b6`; ISR01, 15,751 bytes, `40cfd1204ce36ebe8826acd9f82a39ed71abd27780074b6eacccb4557538a2c5`. The global64 SMT-LIB member digest matches JSON/manifest; ISR01 manifest-listed files pass size/SHA-256 checks (8/8).
- **Interpretation:** UNKNOWN/timeouts remain INCONCLUSIVE, not UNSAT. No general SHA-256 injectivity, message/digest collision, SHA-256d, Bitcoin or ECDLP result follows. CL-007 remains OPEN_NOT_PROVEN. Independent mathematical review remains pending.
