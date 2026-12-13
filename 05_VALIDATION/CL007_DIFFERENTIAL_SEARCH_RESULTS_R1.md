# CL-007 Differential Search Results R1

**Report ID:** ARAKR-CL007-DIFF-RESULTS-R1  
**Execution date:** 2026-12-13 (Europe/Budapest)  
**Canonical experiment source commit:** `894ea0fb411f2291835e587d1588227844675665`  
**Experiment branch:** `research/cl007-differential-bidirectional-r1`  
**Canonical GitHub Actions run:** [Python research run #49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237)  
**Solver:** Z3 5.5.0  
**Schedule:** fixed single-block SHA-256 schedule for the padded message `abc`; fixed SHA-256 round constants K.  
**Model:** free-start reduced-round compression `C_r(H)=H+P_r(H)`, with arbitrary 256-bit chaining states and fixed W/K.  
**Classification:** EXECUTED POSITIVE WITNESSES + EXECUTED UNKNOWN/TIMEOUT CONTROLS + ARCHIVED SMT-LIB FORMULAE.

## 1. Main result

The previously implemented T3-constrained differential solver was run without pinning a known state or known difference. It returned a new witness for each of r=1 and r=2.

Both pairs were checked by:
1. the Python reference compression path in `cl007_multirc_probe.py`;
2. a separate reduced-round compression path built from `sha256_round_inverse.forward_round`;
3. the Z3 32-bit BitVec forward model through `cl007_bitvector.verify_collision_pair`.

The experiment log explicitly reports `independent_round_impl=PASS bitvector_model=PASS` for both witnesses.

These are free-start reduced-round compression collisions for the specified fixed schedule. They are not SHA-256 message/digest collisions, not Bitcoin transaction collisions, not arbitrary preimages, and not a result about the full 64-round compression map.

## 1.1 Symbolic variable count

Each unpinned T3 differential query declares:
- 8 × 32-bit chaining-state words H: 256 symbolic bits;
- 2r × 32-bit T3 difference parameters: 64r symbolic bits;
- Delta is derived exactly from those parameters and is not declared as a second independent 256-bit vector.

Therefore the declared free bit-vector widths are:
- r=1: 256 + 64 = **320 bits**;
- r=2: 256 + 128 = **384 bits**.

These are formula variable widths, not a practical search-space estimate or a complexity bound. Solver propagation and the nonlinear bit-vector constraints determine actual runtime; the measured 30.428 ms and 4,084.922 ms in the canonical PR run (and 37.891 ms / 4,805.499 ms in the master rerun) must not be extrapolated as a generic attack cost.

## 2. r=1 witness

Solver status: `DIFFERENTIAL_COLLISION_FOUND`  
Measured elapsed time: **30.428 ms**  
Z3 formula SHA-256:

```text
dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66
```

H1 (8 × 32-bit words):

```text
00380010 40d00083 5004175b 00000000
2500ccfa 13efef03 03bf3749 00000000
```

H2:

```text
048101d4 3c86febf 544d191f fbb6fe3c
2d00dcb9 0befdf44 0bbf4708 f7fff041
```

Delta = H2 − H1 modulo 2^32:

```text
044901c4 fbb6fe3c 044901c4 fbb6fe3c
08000fbf f7fff041 08000fbf f7fff041
```

T3 free parameters: `d=044901c4`, `e=08000fbf`.

Common compression output:

```text
c039b23a 41080093 90d417de 5004175b
c4643d4d 38f0bbfd 17af264c 03bf3749
```

Independent round implementation: **PASS**.  
Z3 BitVec forward recompression: **PASS**.

## 3. r=2 witness

Solver status: `DIFFERENTIAL_COLLISION_FOUND`  
Measured elapsed time: **4,084.922 ms**  
Z3 formula SHA-256:

```text
bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea
```

H1:

```text
01494557 4b5c3218 6a0e8807 2c1692a1
7a052068 4e28c036 57d80038 ec17fee0
```

H2:

```text
41554597 94944668 2a0287c7 e2de7e51
418c00a9 6f5b3036 90511ff7 cae58ee0
```

Delta = H2 − H1 modulo 2^32:

```text
400c0040 49381450 bff3ffc0 b6c7ebb0
c786e041 21327000 38791fbf decd9000
```

T3 free parameters: `a=400c0040`, `b=49381450`, `e=c786e041`, `f=21327000`.

Common compression output:

```text
5b610792 f4fb2b89 6b57cd5e 7772c4b9
5abfc54c 08934517 d1dd20a0 3a40bf16
```

Independent round implementation: **PASS**.  
Z3 BitVec forward recompression: **PASS**.

## 4. Direct-target and bidirectional controls

The direct fixed-target alternate-preimage query and the bidirectional midpoint query were each given a 10,000 ms solver timeout.

| Query | Status | Elapsed | Formula SHA-256 |
|---|---|---:|---|
| Direct fixed target, r=1 | UNKNOWN / timeout | 10,002.236 ms | `0c15f6f172b2bcd61efacfafb4912b1fd40a6ebaffaa8ef5b3e08995a6b484b7` |
| Bidirectional midpoint m=0, r=1 | UNKNOWN / timeout | 10,002.450 ms | `5992d3aee5bea20d6b42ac767f40f171aabd4e8cba1bb188a50d01dd086dc8a6` |
| Direct fixed target, r=2 | UNKNOWN / timeout | 10,003.896 ms | `503cdbdce4eb61a07573a8ae200b34a37e43701076bb31fa668d35a58bf7bf66` |
| Bidirectional midpoint m=1, r=2 | UNKNOWN / timeout | 10,015.388 ms | `1c9ee08fe2d46081adfcb4e68b20f0bf21301d32fddb6ce323124f62610b95a1` |

Every timeout remains UNKNOWN. No timeout is interpreted as UNSAT or as evidence that an alternate preimage does not exist.

The midpoint formula is exact but is not a proven meet-in-the-middle speedup. The same unknown chaining state appears on both sides. The results above do not establish that the bidirectional encoding is faster than the direct encoding.

## 4.1 Downloaded artifact integrity check

The Actions artifact ZIP was downloaded and inspected in the research runtime:
- ZIP: `cl007-differential-results-16650448326.zip`.
- Entries: **13** — six `.smt2` formulas, six per-query `.json` records and one `manifest.json`.
- Manifest schema: `ARAKR-CL007-DIFFERENTIAL-RESULTS-R1`.
- Manifest source revision: `894ea0fb411f2291835e587d1588227844675665`.
- Manifest: 64 schedule words and 64 SHA-256 round constants recorded.
- All six archived formula files were re-hashed locally; every SHA-256 matched the corresponding JSON `formula_sha256`.
- Recomputed ZIP SHA-256: `d4dbae2dcbc0227e5741997f5095c2e142c620ccb297365818a6a424555f6afb`, matching the digest reported by GitHub Actions.

This verifies the integrity and internal linkage of the downloaded experiment archive. It is an artifact-integrity check, not an independent mathematical proof of the SHA-256 model.

## 4.2 Post-merge master execution — second r=2 witness

**Master source commit:** `6a860adf36af35b27a53adeea77b1b0a10296577`  
**Master Python Actions:** [run #49054641895](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895) — SUCCESS.  
**Master CPU Actions:** [run #49054641750](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641750) — SUCCESS.

The post-merge master run repeated the experiment:
- Python unittest: **159 tests, PASS**.
- CL-007 BitVec forward-model audit: PASS.
- Existing r=1, r=2, r=3 elimination stress audit: PASS at 10,000 samples per depth, with 10,000 reconstructions, 10,000 eliminated-tail checks and 20,000 residual checks at each depth.
- The r=1 T3 search returned the same witness recorded in Section 2; 37.891 ms; independent Python-round and BitVec forward checks PASS.
- The r=2 T3 search returned a **different valid collision pair** for the same fixed padded-`abc` schedule; 4,805.499 ms. It has the same formula SHA-256 as the earlier r=2 query, because the formula is unchanged but Z3 returned a different satisfying model.

### Additional r=2 master witness

Formula SHA-256:

```text
bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea
```

H1:

```text
b3c663f0 2443b54f 88263001 4ee51798
d824b1b5 97e7003a 93001c32 40649292
```

H2:

```text
7e6e86fb f755b54f bd7e0cf6 7bd31798
dbe55209 c4a34f2b 8f3f7bde 13a843a1
```

Delta = H2 − H1 modulo 2^32:

```text
caa8230b d3120000 3557dcf5 2cee0000
03c0a054 2cbc4ef1 fc3f5fac d343b10f
```

T3 free parameters:

```text
a=caa8230b, b=d3120000, e=03c0a054, f=2cbc4ef1
```

Common compression output:

```text
b12a6879 5a7e2928 3bec93f1 7328cce7
ece42869 51c4966a 6b24cde7 d84b92cc
```

The two states are distinct and satisfy the same full eight-word compression output under the declared fixed W/K schedule. Both the independent Python round implementation and the existing Z3 BitVec forward model accepted the pair.

### Master artifact integrity

The master experiment uploaded [artifact #16650694181](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895/artifacts/16650694181).

The downloaded ZIP `cl007-differential-master-postmerge.zip` contains 13 entries: six SMT-LIB formulas, six JSON result files and one manifest. The manifest identifies source revision `6a860adf36af35b27a53adeea77b1b0a10296577`, 64 schedule words and 64 K constants. All six formula files were re-hashed locally; their SHA-256 values match the corresponding JSON `formula_sha256` fields.

Recomputed ZIP SHA-256:

```text
787024ab4104b6c543544d760c79559fa388d0acaae7d024bb338f29a2d32aae
```

This matches the digest reported by GitHub Actions for the uploaded artifact. This is a reproducibility/integrity check, not an independent mathematical proof of the cipher model.

The master run's direct fixed-target and bidirectional midpoint control queries remained `UNKNOWN` after 10-second timeouts. They remain UNKNOWN, not UNSAT.

## 4.3 Final post-PR106 master rerun — same r=1/r=2 witnesses reproduced

**Master commit:** `fbc742ae1221d38ef6884c1e68219ab39ac4ab68`  
**Python Actions:** [run #49055583380](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055583380) — SUCCESS.  
**CPU Actions:** [run #49055582962](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055582962) — SUCCESS.

The final master run completed:
- Python unittest: **159 tests, PASS**.
- CL-007 BitVec forward-model audit: PASS.
- Existing elimination stress audit: r=1, r=2 and r=3 all PASS at 10,000 samples per depth.
- CPU Linux/GCC and Windows/MSVC: PASS.

The unpinned T3 differential search reproduced the canonical r=1 and r=2 witness pairs:
- r=1: **29.976 ms**, formula SHA-256 `dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66`.
- r=2: **4,090.011 ms**, formula SHA-256 `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`.

Both passed independent Python-round recompression and the existing Z3 BitVec forward model. The r=2 model returned the canonical PR pair from Section 3; the distinct additional r=2 pair from the earlier master run #49054641895 remains separately recorded in Section 4.2. The same formula may yield different satisfying models across solver runs.

The final master artifact is [#16651900289](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055583380/artifacts/16651900289). The downloaded ZIP contains 13 entries: six SMT-LIB formulas, six JSON result files and one manifest. The manifest source revision is `fbc742ae1221d38ef6884c1e68219ab39ac4ab68`. All six formula files were re-hashed locally and match the corresponding JSON `formula_sha256`.

Recomputed ZIP SHA-256:

```text
1701cf77b1b884bad4a66f033b213294e0b49419f1697c30052856f416934c2c
```

This matches the digest returned by GitHub Actions. Direct fixed-target and bidirectional midpoint controls again returned UNKNOWN after their 10-second solver limits, not UNSAT.


## 4.4 Post-PR #109 master verification — canonical witnesses reproduced

**Master commit:** `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`  
**Python Actions:** [run #49056297347](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347) — SUCCESS, 159 unittest tests.  
**CPU Actions:** [run #49056297379](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297379) — SUCCESS (Linux/GCC and Windows/MSVC).

The latest master run completed the BitVec forward-model audit and the existing r=1/r=2/r=3 elimination stress audit at 10,000 samples per depth (10,000 reconstructions, 10,000 eliminated-tail checks and 20,000 residual checks at each depth). Targeted pytest groups passed: scalar-tensor 47, GI dimensional 14, CL-007 one-round 12 and CL-007 two-round 6.

The unpinned T3 differential search reproduced the already archived witnesses:
- r=1: **27.141 ms**, same pair as Section 2; formula SHA-256 `dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66`.
- r=2: **3,835.708 ms**, same pair as Section 3; formula SHA-256 `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`.

Both pairs passed the separate Python-round implementation and the Z3 BitVec forward model. This run did **not** produce another distinct r=2 pair: the distinct second r=2 pair remains the earlier master result in Section 4.2 / run #49054641895. The same SMT formula can return different satisfying models across solver runs.

Direct fixed-target r=1/r=2 and bidirectional midpoint r=1/r=2 controls all returned UNKNOWN at their 10-second limits. UNKNOWN is not UNSAT; no midpoint speedup is claimed.

### Latest master artifact integrity

The CL-007 archive [#16651881906](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347/artifacts/16651881906) contains 13 entries: six SMT-LIB formulas, six JSON result records and a manifest. The downloaded ZIP SHA-256 was recomputed locally as:

`8329ccf530d4ae7b01bc6e9a62d20b284e8af0a5afd3d4dfe965e1c8ddb41932`

This matches the GitHub Actions digest. All six SMT-LIB files were re-hashed locally; each matched its paired JSON `formula_sha256`. The manifest source revision is the merge commit above.

The separate ISR01 trace archive [#16651279198](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347/artifacts/16651279198) contains 10 entries and three compression JSONL traces of 64 records each (192 total). Its ZIP SHA-256 is `f9d30d7415c1249082b8a0ec5e7f15b928f3034f833b9c2773cee9bd042bab8e`; all nine manifest-listed member hashes matched on local recomputation. Its manifest source revision is `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`.

This is a reproducibility and artifact-integrity result, not an independent mathematical proof of T1–T5 or the full 64-round compression map.

## 4.5 PR #112 / PR #114 — r=3 and full 64-round query results

### r=3 T3-constrained query

The preregistered fixed padded-abc, free-start r=3 T3 query was executed with a 60,000 ms solver timeout:

| Run | Result | Elapsed | Formula SHA-256 |
|---|---|---:|---|
| PR #112 head (Python run #49058242006) | UNKNOWN / timeout | 60,008.455 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| PR #114 head (Python run #49059829595) | UNKNOWN / timeout | 60,175.362 ms | `3313f92113876b19c1fbf2cf7eb758a06fe27be3b823c07897bd7036541c4108` |
| PR #114 post-merge master (#49060351343) | UNKNOWN / timeout | 60,013.627 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |

The PR #114 and master r=3 queries both preserve UNKNOWN; no r=3 collision witness was found, and no UNSAT result was obtained. Their exact serialized formula hashes are preserved separately in the respective 15-entry differential ZIPs. A matching result label across runs is not a proof of byte-identical formulae; compare the exact archived SMT-LIB files.

### Unrestricted full 64-round global two-state query

The separate global query uses the fixed complete padded-abc schedule and standard SHA-256 K constants, with all 8 words of H1 and all 8 words of nonzero Delta unconstrained (512 symbolic bits), H2=H1+Delta modulo 2^32. It applies no T3 or reduced-round restriction. The exact collision equation is `P64(H1+Delta;W)-P64(H1;W)=-Delta mod 2^32`.

| Run | Result | Elapsed | Complete domain | Formula SHA-256 |
|---|---|---:|---|---|
| PR #114 Python #49059829595 | UNKNOWN / timeout | 64,885.156 ms | `true` | `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` |
| Post-merge master #49060351343 | UNKNOWN / timeout | 65,063.122 ms | `true` | `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` |

Both runs used Z3 5.5.0 and returned `reason_unknown=timeout`. In both JSON records `complete_domain_query=true`; no additional assertions restricted the complete pair domain. The same formula SHA-256 was produced in both runs. This is a reproducible INCONCLUSIVE result, not an injectivity proof and not a collision witness.

### Exact archive integrity

- PR #114 full 64-round archive [#16652489452](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49059829595/artifacts/16652489452): ZIP SHA-256 `54a024d3d0fa7bdfffb2a3de6ca4e5d389c4d27fcf373cb645d1d1e2fdfe5b38`; ZIP contains JSON, exact SMT-LIB and manifest. Downloaded ZIP digest matches GitHub; formula hash matches JSON and manifest.
- Master full 64-round archive [#16653129787](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129787): ZIP SHA-256 `26d8774024587b30e0cd79243b96afa919b5c0c0bcc30382a88158a9a1920a16`; source revision `fba7bb38c50394d6760ba5377a8fc0558107deca`; downloaded ZIP digest and formula hashes independently matched GitHub / JSON / manifest.
- Master differential archive [#16653129589](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129589): ZIP SHA-256 `3cb8b94b2c74a3d7f26e8ddcd15bed2eaa50ace37df8a623527a7a7eb470ed4a`; all seven SMT-LIB files matched their corresponding JSON formula hashes.
- Master ISR01 archive [#16652874908](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16652874908): ZIP SHA-256 `9483e5aba7ade90a0a778943b5bd88befc35fd4710955534c6b57d539b0b26ed`; all nine internal file checksums and file sizes matched; three traces contain 64 records each (192 total).

The master Python workflow also reports `GLOBAL INJECTIVITY: NONINJECTIVE` during the separate finite-state preimage-fiber toy adapter demonstration. That message refers to the demonstration's own small finite-domain model and witness, not the CL-007 64-round SHA-256 compression formula. The dedicated 64-round query is the later `GLOBAL_64R_TWO_STATE_QUERY` step and returned UNKNOWN/timeout.

### Current scientific classification

- r=1/r=2: two distinct r=2 pairs and the canonical r=1 pair remain verified for fixed padded-abc reduced-round compression.
- r=3: the necessary-T3 query has been run repeatedly, but all executions are UNKNOWN/timeout; neither a collision nor UNSAT has been established.
- 64 rounds: the complete unrestricted two-state fixed-schedule query has been run on PR and master; both executions are UNKNOWN/timeout with `complete_domain_query=true`.
- The full fixed-schedule injectivity question remains OPEN / NOT PROVEN. No all-schedules statement, SHA-256 message/digest collision, SHA-256d or Bitcoin claim follows from these experiments.


## 4.5 r=3 T3-constrained query — PR and master execution history

The fixed padded-abc, free-start r=3 query uses the necessary T3 difference subgroup
and a 60,000 ms solver timeout. The repeated executions are:

| Execution | Result | Elapsed | Formula SHA-256 |
|---|---|---:|---|
| PR #112 head — Python #49058242006 | UNKNOWN / timeout | 60,008.455 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| PR #112 merge master — Python #49058607156 | UNKNOWN / timeout | 60,011.828 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| PR #114 head — Python #49059829595 | UNKNOWN / timeout | 60,175.362 ms | `3313f92113876b19c1fbf2cf7eb758a06fe27be3b823c07897bd7036541c4108` |
| PR #114 merge master — Python #49060351343 | UNKNOWN / timeout | 60,013.627 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| Post-PR #115 master — Python #49061454241 | UNKNOWN / timeout | 60,012.554 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |
| Post-PR #118 master — Python #49063317620 | UNKNOWN / timeout | 60,013.015 ms | `17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80` |

No execution returned an r=3 collision witness or UNSAT. UNKNOWN is inconclusive; it is
not evidence that no r=3 collision exists. The T3 subgroup remains a necessary condition,
not a sufficient collision construction. The 10,000-sample-per-depth elimination audit
tests reconstruction/residual identities and is not an r=3 collision search.

## 4.6 Post-PR #118 master differential rerun

**Master / workflow source revision:** `d75391906a11ea7a607f6fb690bbd10a53ca7436`.
The last source-bearing implementation revision remains PR #114
`fba7bb38c50394d6760ba5377a8fc0558107deca`.

Python Actions [#49063317620](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317620)
completed SUCCESS; the differential experiment used Z3 5.5.0 and the fixed padded-abc
W/K schedule.

### r=1 witness

- Status: `DIFFERENTIAL_COLLISION_FOUND`; elapsed 40.818 ms.
- Formula SHA-256: `dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66`.
- Independent round implementation: PASS; Z3 BitVec forward model: PASS.

H1 (left):
```text
00380010 40d00083 5004175b 00000000 2500ccfa 13efef03 03bf3749 00000000
```
H2 (right):
```text
048101d4 3c86febf 544d191f fbb6fe3c 2d00dcb9 0befdf44 0bbf4708 f7fff041
```
Delta = H2 − H1 modulo 2^32:
```text
044901c4 fbb6fe3c 044901c4 fbb6fe3c 08000fbf f7fff041 08000fbf f7fff041
```
Common output:
```text
c039b23a 41080093 90d417de 5004175b c4643d4d 38f0bbfd 17af264c 03bf3749
```

### r=2 witness

- Status: `DIFFERENTIAL_COLLISION_FOUND`; elapsed 5,933.570 ms.
- Formula SHA-256: `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`.
- Independent round implementation: PASS; Z3 BitVec forward model: PASS.

H1 (left):
```text
01494557 4b5c3218 6a0e8807 2c1692a1 7a052068 4e28c036 57d80038 ec17fee0
```
H2 (right):
```text
41554597 94944668 2a0287c7 e2de7e51 418c00a9 6f5b3036 90511ff7 cae58ee0
```
Delta = H2 − H1 modulo 2^32:
```text
400c0040 49381450 bff3ffc0 b6c7ebb0 c786e041 21327000 38791fbf decd9000
```
Common output:
```text
5b610792 f4fb2b89 6b57cd5e 7772c4b9 5abfc54c 08934517 d1dd20a0 3a40bf16
```

Both are reduced-round, free-start compression-map witnesses for the fixed padded-abc
schedule. They are not full SHA-256 message/digest collisions, not SHA-256d collisions,
and not Bitcoin results.

### Controls and adjacent queries

- Direct fixed-target r=1: UNKNOWN / timeout at 10,002.395 ms.
- Bidirectional fixed-target r=1 midpoint 0: UNKNOWN / timeout at 10,002.548 ms.
- Direct fixed-target r=2: UNKNOWN / timeout at 10,003.856 ms.
- Bidirectional fixed-target r=2 midpoint 1: UNKNOWN / timeout at 10,017.611 ms.
- r=3 T3-constrained query: UNKNOWN / timeout at 60,013.015 ms; no witness or UNSAT.
- The separate full 64-round query is recorded in `CL007_64R_GLOBAL_QUERY_EXECUTION_REPORT_R1.md`; it returned UNKNOWN / timeout at 64,861.136 ms.

### Artifact record

- Differential formulas/results artifact #16655295495: 17,358 bytes; GitHub artifact API digest
  `sha256:994d1267fda0ed8293dfafb6c5f3aa2c45b13bc634fe90f821fb0e18fc06caed`.
- Global 64-round artifact #16655335732: 111,686 bytes; GitHub artifact API digest
  `sha256:59cd67324cbee79b3b3a520d4a71bcbf8816be76c341696a9467dbf210bf24af`.
- ISR01 trace artifact #16654289516: 15,753 bytes; GitHub artifact API digest
  `sha256:4c9ac00cde4f867fb9ac95b46159bb5a17489a038b931b0b8edc2e0cd9bea8cf`.

The artifact digests are the values returned by GitHub Actions; a fresh local ZIP
download/re-hash was not performed in this synchronization. The toy adapter's
`GLOBAL INJECTIVITY: NONINJECTIVE` log is a result for its separate finite toy domain,
not the dedicated CL-007 64-round query, which returned UNKNOWN.

## 5. What the result establishes

For the specific fixed abc schedule:
- the one-round free-start compression map is non-injective;
- the two-round free-start compression map is non-injective;
- the T3-constrained differential formulas found valid collision witnesses without pinning the known witness states;
- both returned pairs survived independent Python-round and symbolic BitVec forward verification.

The positive collision witnesses do not depend on assuming that all T3 subgroup elements are realizable; the concrete states were checked through the full eight-word forward compression map. T3 is a search-space restriction whose proof still awaits independent review.

## 6. What remains open

- The fixed-schedule r=3 T3-constrained search was executed under PR #112/#114 and master; all bounded runs returned UNKNOWN/timeout. No r=3 collision witness or UNSAT conclusion.
- The complete unrestricted 64-round two-state fixed-schedule query was executed on PR #114 and master; both returned UNKNOWN/timeout with `complete_domain_query=true`. No injectivity proof or collision witness.
- No full SHA-256 digest or message collision was found.
- No arbitrary SHA-256 preimage was recovered.
- No claim is made about Bitcoin addresses, private keys or ECDLP.
- Independent mathematical review of T1–T5 and the new solver encodings remains pending.

The next gate is independent review of T1–T5 and the exact QF_BV query construction, followed by improving the r=3 and 64-round solver encodings/resource strategy while preserving all UNKNOWN results. The r=3 and full 64-round queries have already been executed; further runs are separate experiments and must retain exact formulas, timeouts and artefacts.

## 7. Reproduction

The canonical successful experiment, logs and exact formula archive are available at:
- [GitHub Actions run #49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237)
- [CL-007 differential formula archive #16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326)
- The same run also uploaded the separate pre-existing ISR01 SHA-256d trace artifact #16650008938; it is not the CL-007 formula archive.

An earlier matching witness run [#49053406522](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49053406522) first recorded the independently checked r=1/r=2 pairs; the canonical run above repeated the search and archived all exact SMT-LIB formulae.

The experiment command in the branch workflow is:

```bash
PYTHONPATH=04_IMPLEMENTATIONS/Python \
  python 04_IMPLEMENTATIONS/Python/cl007_differential_demo.py \
  --timeout-ms 10000
```

The exact source commit used by the canonical experiment is recorded at the top of this report. The later documentation commits do not alter the solver formulae or the archived result vectors.
