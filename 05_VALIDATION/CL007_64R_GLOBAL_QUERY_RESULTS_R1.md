# CL-007 r=3 and Global 64-Round Query Results R1

**Execution date:** 2026-12-13 (Europe/Budapest)  
**Source-bearing master commit:** `fba7bb38c50394d6760ba5377a8fc0558107deca`  
**Latest documentation / verification snapshot:** `d75391906a11ea7a607f6fb690bbd10a53ca7436` (PR #118 merge; documentation-only)  
**PR:** [#114 — Research: run complete 64-round fixed-schedule two-state query](https://github.com/NagyLP/ARAKR-RESEARCH/pull/114)  
**Classification:** EXECUTED / UNKNOWN-TIMEOUT / ARTIFACTS HASH-VERIFIED  
**Scientific status:** CL-007 remains OPEN / NOT PROVEN.

## 1. Executive outcome

- The preregistered r=3 T3-constrained fixed-schedule query was executed on PR #114 and on the post-merge master. Both returned UNKNOWN/timeout at approximately 60 seconds. No r=3 collision witness was found; no UNSAT result was obtained.
- The separate complete-domain 64-round two-state query was executed on PR #114 and post-merge master for the complete padded-abc schedule. Both returned UNKNOWN/timeout at approximately 65 seconds with `complete_domain_query=true`. No injectivity or non-injectivity conclusion follows.
- The r=1/r=2 positive witnesses continue to reproduce and pass independent forward validation. The repository has two distinct r=2 witness pairs, not three.

## 2. r=3 T3-constrained query

Model: fixed padded-abc W/K schedule, free-start three-round compression, necessary T3 difference subgroup with six free 32-bit difference words. Timeout: 60,000 ms. Solver: Z3 5.5.0.

| Execution | Result | Elapsed | Formula SHA-256 |
|---|---|---:|---|
| PR #112 head / Python #49058242006 | UNKNOWN / timeout | 60,008.455 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| PR #114 head / Python #49059829595 | UNKNOWN / timeout | 60,175.362 ms | `3313f92113876b19c1fbf2cf7eb758a06fe27be3b823c07897bd7036541c4108` |
| PR #114 post-merge master / Python #49060351343 | UNKNOWN / timeout | 60,013.627 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| Post-PR #118 master / Python #49063317620 | UNKNOWN / timeout | 60,013.015 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |

The serialized formula hash differs between the PR #114 branch run and its master rerun; the exact SMT-LIB is retained in each Actions artifact. The result status is consistently UNKNOWN/timeout. Do not treat UNKNOWN as UNSAT or as evidence of injectivity.

## 3. Complete unrestricted 64-round two-state query

### 3.1 Exact formula and scope

For one fixed complete 64-word padded-abc W schedule and the standard SHA-256 K constants, define the 64-round compression map `C64(H)=H+P64(H)` modulo 2^32 word-wise. The solver represents every ordered pair of distinct states using:

- 8 arbitrary 32-bit words for H1;
- 8 arbitrary 32-bit words for Delta (512 symbolic input bits total);
- H2 = H1 + Delta modulo 2^32;
- constraint Delta != 0;
- exact collision equation `P64(H1+Delta;W)-P64(H1;W)=-Delta (mod 2^32)`.

No T3, T1, T2 or reduced-round structural restriction is imposed. Therefore, for this fixed schedule, an UNSAT result on the original formula would exclude all distinct-state pairs, conditional on correctness of the SHA-256 model and solver. The experiment timed out before reaching SAT or UNSAT.

### 3.2 Executed results

| Execution | Result | Elapsed | `complete_domain_query` | Formula SHA-256 |
|---|---|---:|---|---|
| PR #114 Python #49059829595 | UNKNOWN / timeout | 64,885.156 ms | `true` | `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` |
| Post-merge master Python #49060351343 | UNKNOWN / timeout | 65,063.122 ms | `true` | `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` |
| Post-PR #118 master Python #49063317620 | UNKNOWN / timeout | 64,861.136 ms | `true` | `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` |

Both used Z3 5.5.0, timeout 60,000 ms, `reason_unknown=timeout`, no witness states and no common output. The AST-based scope guard recorded `complete_domain_query=true` in both runs. The exact formula SHA-256 is identical across both executions.

**Interpretation:** INCONCLUSIVE. The complete fixed-schedule injectivity question remains OPEN / NOT PROVEN. No UNSAT or SAT claim is made.

## 4. Artefact integrity

| Run / artefact | Contents | ZIP SHA-256 | Local verification |
|---|---|---|---|
| PR #114 CL-007 differential #16652324990 | 15 entries; r=1/r=2/r=3 formulae and direct/midpoint controls | `0ed762945334796a1201bd7b5878a3a65b0bede39f6759f6ec7aa8659c2cd90d` | 7/7 SMT-LIB formula hashes matched JSON records |
| PR #114 global 64-round #16652489452 | JSON + exact SMT-LIB + manifest | `54a024d3d0fa7bdfffb2a3de6ca4e5d389c4d27fcf373cb645d1d1e2fdfe5b38` | ZIP digest matched GitHub; formula hash matched JSON + manifest |
| PR #114 ISR01 #16653555771 | 10 entries; three 64-record compression traces | `8aac9168ac962292bb847644bdba5eb1e74484068b22b8ec147dab2ebc9836a8` | 9/9 manifest file sizes and checksums matched; 192 records total |
| Master CL-007 differential #16653129589 | 15 entries; r=1/r=2/r=3 and controls | `3cb8b94b2c74a3d7f26e8ddcd15bed2eaa50ace37df8a623527a7a7eb470ed4a` | 7/7 SMT-LIB formula hashes matched JSON records |
| Master global 64-round #16653129787 | JSON + exact SMT-LIB + manifest | `26d8774024587b30e0cd79243b96afa919b5c0c0bcc30382a88158a9a1920a16` | ZIP digest matched GitHub; formula hash matched JSON + manifest; source revision is master merge commit |
| Master ISR01 #16652874908 | 10 entries; three 64-record compression traces | `9483e5aba7ade90a0a778943b5bd88befc35fd4710955534c6b57d539b0b26ed` | 9/9 manifest file sizes and checksums matched; 192 records total |

Formula SHA-256 for both global 64-round executions: `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.

## 5. CI and adjacent checks

- PR #114: Python #49059829595, CPU #49059829557, SHA-02 #49059829580, CBlockHeader #49059829590 and TupleHash #49059829537 — all SUCCESS.
- Post-merge master: Python #49060351343 SUCCESS (164 unittest tests); CPU #49060351320 SUCCESS (Linux/GCC and Windows/MSVC).
- BitVec audit PASS; 10,000-per-depth elimination stress at r=1,2,3 PASS; targeted pytest groups PASS (47 scalar-tensor, 14 GI dimensional, 12 CL-007 one-round, 6 CL-007 two-round).
- ISR01 trace generated and uploaded; three compression blocks with 64 records each.

## 6. Log disambiguation

The Python job also emits a line `GLOBAL INJECTIVITY: NONINJECTIVE` during the separate finite-state preimage-fiber toy adapter demonstration. That line refers to the toy adapter's own finite domain and witness pair `((1,1),(2,0))`, formula SHA-256 `a2cc93f051998df8b7f0494d876dc3ad13912ae7a33aeeee2bc653d25ec9a5b0`. It is not the CL-007 SHA-256 64-round query. The dedicated `GLOBAL_64R_TWO_STATE_QUERY` step later in the same Python job returned UNKNOWN/timeout.

## 7. What this does not establish

- No r=3 collision witness and no r=3 UNSAT result.
- No 64-round collision witness and no 64-round injectivity result for the fixed padded-abc schedule.
- No injectivity theorem for all SHA-256 message schedules.
- No SHA-256 message/digest collision, SHA-256d collision, Bitcoin transaction collision, ECDLP result or private-key recovery.
- No independent external mathematical review of T1–T5; the internal re-derivation remains internal review only.

CL-007 remains OPEN_NOT_PROVEN. SHA-03 and ARAKR training remain LOCKED.


## 8. Historical post-PR #115 master push rerun (before PR #116 and PR #118 documentation merges)

**Master source baseline:** `fba7bb38c50394d6760ba5377a8fc0558107deca` (PR #114). The push was triggered by documentation HEAD `3fd59f6940c1ee1a4be47fd7a9f9963e883e8a9a`; PR #116 later reconciled documentation only.

- Python [#49061454241](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241): SUCCESS, 164 unittest tests; BitVec audit PASS; 10k-per-depth elimination stress r=1/r=2/r=3 PASS; pytest groups 47/14/12/6 PASS.
- CPU [#49061453961](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061453961): SUCCESS (Linux/GCC and Windows/MSVC).
- r=3 T3 query: UNKNOWN/timeout 60,012.554 ms, Z3 5.5.0, formula SHA `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80`.
- Full unrestricted 64-round two-state query: UNKNOWN/timeout 64,371.706 ms, `complete_domain_query=true`, formula SHA `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- Differential artifact #16654266142 ZIP SHA `991ad7e3410b578f45f035d5d0d67268e79e8c60763d2ae0db89ff9a73532196`.
- Global 64r artifact #16653882382 ZIP SHA `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`; exact formula hash matched JSON/manifest.
- ISR01 artifact #16653408637 ZIP SHA `f6f6c49183694b9a64e322a4bd6fbb96c96acaec13dfdfb812bbfee5fff9a657`; 8/8 manifest-listed file size/checksum pairs matched locally, three traces x64=192 records.

These repeated UNKNOWN outcomes are inconclusive; they are neither UNSAT nor evidence for injectivity. CL-007 remains OPEN_NOT_PROVEN.


## 9. Post-PR #118 master push rerun

- Documentation snapshot / workflow source revision: `d75391906a11ea7a607f6fb690bbd10a53ca7436`; last source-bearing implementation revision: PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`.
- Python [#49063317620](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317620) SUCCESS; 164 unittest tests; CPU [#49063317588](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317588) SUCCESS (Linux/GCC and Windows/MSVC).
- r=3 T3-constrained query: UNKNOWN/timeout 60,013.015 ms; formula SHA-256 `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80`.
- Full unrestricted 64-round two-state query: UNKNOWN/timeout 64,861.136 ms; `complete_domain_query=true`; formula SHA-256 unchanged at `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- Neither query returned SAT or UNSAT. Both remain INCONCLUSIVE; CL-007 remains OPEN_NOT_PROVEN.
- Global 64r artifact #16655335732 (111,686 bytes), GitHub artifact API digest `sha256:59cd67324cbee79b3b3a520d4a71bcbf8816be76c341696a9467dbf210bf24af`.
- Differential artifact #16655295495 (17,358 bytes), GitHub artifact API digest `sha256:994d1267fda0ed8293dfafb6c5f3aa2c45b13bc634fe90f821fb0e18fc06caed`.
- ISR01 artifact #16654289516 (15,753 bytes), GitHub artifact API digest `sha256:4c9ac00cde4f867fb9ac95b46159bb5a17489a038b931b0b8edc2e0cd9bea8cf`. The uploaded ISR01 bundle contains 10 files; the trace-format tests passed with 192 round records.
- Artifact digests above are the GitHub Actions artifact API values. A fresh local download and ZIP rehash was not performed for this rerun.
