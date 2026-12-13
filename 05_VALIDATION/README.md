# Validation

**Documentation snapshot:** 2026-12-13  
**Source baseline covered by this validation snapshot:** `fba7bb38c50394d6760ba5377a8fc0558107deca` (PR #114; last source-bearing revision). **Documentation/verification base for this update:** `d75391906a11ea7a607f6fb690bbd10a53ca7436` (post-PR #118 master).

## Evidence labels

- `PLANNED` — scheduled or specified, not implemented.
- `THEORETICAL` — result derived mathematically, with derivation archived.
- `IMPLEMENTED` — code exists; no execution implied.
- `EXECUTED` — test or experiment actually ran and output is archived.
- `VERIFIED` — result checked against an authoritative oracle or test vector.
- `INDEPENDENTLY_VERIFIED` — separate implementation or independent reviewer reproduced the result.
- `REJECTED` — claim or implementation failed defined acceptance criteria.

## Validation gates

1. Specification and test oracle fixed.
2. Inputs and environment pinned.
3. Implementation compiled or invoked.
4. Exact command and exit status archived.
5. Output compared with expected output.
6. Independent implementation/reviewer used where required.
7. Discrepancies recorded, never silently overwritten.

## Current repository evidence

- **SHA-02:** Python Genesis reference, pinned Core `CBlockHeader::GetHash()` and PoW integration, and native Core-internal C1 midstate readback are executed. The 192-round CSV/JSONL trace and C++ cross-check are archived; this is not historic R8 provenance. Independent source review remains open in [Issue #7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7). See [C1 execution report](SHA02_CORE_C1_MIDSTATE_EXECUTION_REPORT_R1.md).
- **SHAKE256 / TupleHash256:** NIST known-answer vectors, tuple-boundary and encoding edge cases are tested; the recorded PyCryptodome 4.7.0 independent implementation cross-check agrees. The full Keccak-f source/implementation audit remains open in [Issue #4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4).
- **GI:** recurrence and boundary tests are executed. These are synthetic mathematical tests, not empirical validation of the original full GI model. Independent mathematical review remains open in [Issue #5](https://github.com/NagyLP/ARAKR-RESEARCH/issues/5).
- **Scalar–tensor / EFT reduced probe:** PR #73 merged the action-derived sign and dimensional-normalization correction under (-+++); Issue #67 is CLOSED. The preserved `legacy_r1` path retains the earlier runaway for audit. The latest master pytest group is 47/47 PASS. The implementation is a homogeneous 0+1 ODE, not a spatial SPDE.
- **AI model fingerprint:** architecture and canonical-serialization requirements are documented; no real checkpoint fingerprint has been executed.
- **Direct oscillator / PLL phase noise:** no calibrated physical measurement has been performed.

## ISR01 — SHA-256 fixed-round inversion and trace format

- `test_sha256_round_inverse.py`: **9 local tests passed**. Coverage: all 64 K constants, deterministic W values, edge states, 2,048 deterministic random round states, both inverse identities, fixed-schedule 64-round inverse, 64-word schedule, selected SHA-256 known-answer examples, padding-boundary parity against `hashlib`, and Genesis C1/C2/C3 references.
- `test_sha02_isr01_trace.py`: **4 local tests passed**. The ISR01 validator checks exact Genesis input bytes, three 64-round compression files, message schedules, K, T1/T2, round transitions, feed-forward, manifest/checksum integrity and S64/feed-forward distinction.
- Mathematical boundary: the round and fixed-schedule working-state maps are bijective for fixed W/K. Complete compression bijectivity in the initial chaining value is **not proven**; CL-007 remains OPEN_NOT_PROVEN.
- GitHub Actions run [#47929012416](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929012416) passed all 74 tests collected by unittest, generated 192 ISR01 round records and uploaded artifact #16107323420 (90-day retention). PR #66 was subsequently merged by the repository owner; it installs pinned NumPy/pytest and explicitly runs the seven pytest-style scalar-tensor tests. PR run [#47929456813](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47929456813), final-head run [#47930214472](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930214472) and master push run [#47930512450](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47930512450) each report 6 pass / 1 fail. The deterministic non-finite runaway in `test_evolve_field_no_nan_or_inf` is tracked by [Issue #67](https://github.com/NagyLP/ARAKR-RESEARCH/issues/67). Python CI is not green; no source-model correction has been applied. Independent SHA-256 proof review remains a separate gate. See `ISR01_EXECUTION_REPORT_R1.md`.

## CPU timing probe — instrumentation status

- RDTSCP C++ probe: implemented in `04_IMPLEMENTATIONS/Cpp/cpu_timing_probe.cpp`.
- CSV structural validator: implemented in `05_VALIDATION/validate_cpu_timing_probe.py`.
- Sidecar metadata: records CPU identifier, invariant-TSC flag, workload settings and explicit non-entropy status.
- Linux/GCC and Windows/MSVC compile/CLI smoke runs passed in PR #56 CPU workflow [#47721859131](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47721859131).
- These checks confirm compilation, CLI behavior, CSV structure and analysis execution. They do not measure jitter quality or establish entropy.

## CPU timing analysis R1 — merged implementation (PRs #54 and #56)

The analyzer is on master after [PR #54](https://github.com/NagyLP/ARAKR-RESEARCH/pull/54) and [PR #56](https://github.com/NagyLP/ARAKR-RESEARCH/pull/56).

Implemented behavior:
- `analyze_cpu_timing_probe.py` validates one probe CSV and emits a JSON summary.
- Reports count, min/max, mean, median, sample standard deviation, linearly interpolated p05/p25/p75/p95, IQR, median absolute deviation, distinct-value count, repeated-value fraction, zero-delta count and lag-1 adjacent-sample correlation.
- Reports AUX-match/mismatch counts as diagnostics only.
- Adds SHA-256 checksums for both the CSV and metadata sidecar.
- Requires sample indices to be contiguous from zero and rejects mixed workload configurations within one file.
- Requires expected metadata schema, RDTSCP support, valid invariant-TSC flag, CPU brand and UTC timestamp.
- Checks that metadata sample count, iterations per sample and working-set size match the actual CSV values; rejects malformed key/value lines and inconsistent metadata.
- Reports `metadata_consistency: PASS` only after all metadata checks succeed.

Validation evidence:
- Twelve analyzer-specific regression tests passed in PR #56 Python Actions run [#47721859201](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47721859201).
- Analyzer-enabled Linux/GCC and Windows/MSVC CPU smoke passed in [#47721859131](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47721859131).
- SHA-02 PR checks [#47721859178](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47721859178), full-header integration [#47721859093](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47721859093), and TupleHash cross-check [#47721859142](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47721859142) also passed.

Usage:

```bash
python3 05_VALIDATION/validate_cpu_timing_probe.py cpu_timing_probe.csv
python3 05_VALIDATION/analyze_cpu_timing_probe.py cpu_timing_probe.csv --output cpu_timing_analysis.json
```

**Interpretation boundary:** the analyzer provides descriptive sample statistics and metadata consistency checks only. It is not a randomness test, not a min-entropy estimator, not an SP 800-90B assessment, and not an RNG. TSC ticks are not assumed to be core cycles or live core frequency. AUX equality does not prove CPU affinity or absence of interference. No ARAKR entropy estimate or cryptographic output is claimed.

## PR #58 — documentation synchronization merged

[PR #58](https://github.com/NagyLP/ARAKR-RESEARCH/pull/58) merged at `b404cd59812246f8159900668a76063a59162151`. The Python research workflows #475 and #476 completed successfully, and CPU timing smoke runs #72 and #73 also completed successfully. See [the longer-horizon research roadmap](../09_RESEARCH_PROPOSALS/ARAKR_RESEARCH_ROADMAP_R1.md) for phase-noise, model-fingerprint, AI-parameter, WidePipe and integrated-architecture status.


## Post-PR #68 master validation — 2026-12-07

- Current master baseline: 0d6c9a84d3db949f07f7934fcaea9779b6711f3a.
- Python Actions run [#47931825055](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47931825055): dependency install and 74 unittest-discovered tests passed; explicit pytest reports 6 passed / 1 failed in test_evolve_field_no_nan_or_inf because the seeded field trajectory becomes non-finite. ISR01 trace generation and upload were skipped after this failure.
- CPU timing build/smoke run [#47931824865](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/47931824865): SUCCESS on Linux/GCC and Windows/MSVC.
- The prior ISR01 archive #16107323420 was generated by successful run #47929012416; it was not regenerated by the failed post-PR #68 master run.
- Issue #67 remains OPEN. This numerical failure is distinct from ISR01 round inversion. CL-007 remains OPEN_NOT_PROVEN and independent SHA-256 inverse proof review remains pending.


## Scalar–tensor action and reduced-dynamics diagnostic — Issue #67

- `../01_GI_MATHEMATICS/SCALAR_TENSOR_VARIATION_AUDIT_R1.md` records a conditional action variation, metric equation, dimensional audit, and exploratory comparison between the current probe sign and the action-derived sign under an explicit $(-+++)$ convention.
- This is a derivation/diagnostic note only. It does not patch the scalar-tensor model or convert its failed test into a pass.


## CL-007 explicit elimination cascade — PR #90

New implementation and validation modules:

- 04_IMPLEMENTATIONS/Python/cl007_elimination.py
- 05_VALIDATION/test_cl007_elimination_verification.py
- 02_CRYPTOGRAPHY/SHA256d/CL007_MULTIRC_ELIMINATION_CASCADE_R1.md

The verification suite covers 200 deterministic random states at each r=1,2,3 plus six edge states; compares all eight reconstructed input words; reruns compression and compares all eight output words; verifies the eliminated 8-r output coordinates for arbitrary target/free-word pairs; checks that G_r is exactly the first r output discrepancies; checks zero-residual/full-preimage equivalence; validates modulo-2^32 normalization; and tests both forward/inverse round-trip identities through 64 rounds.

The module is discovered by the existing unittest-discovery step; the workflow is not modified. Branch-push run [#49042104414](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49042104414) executed source/test commit 3c70f65914f565bc143a8f7fe5e75832ac2d9e5f: 113 unittest tests in 0.702s, OK; all 12 new elimination tests passed; the four explicit pytest groups passed; ISR01 generation/upload passed. CPU smoke [#49042104427](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49042104427) passed Linux and Windows jobs. Post-merge master run [#49042439485](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49042439485) repeated 113 unittest tests in 0.680s, OK; all 12 elimination tests and the four explicit pytest groups passed; ISR01 generation/upload passed. Post-merge CPU run [#49042439386](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49042439386) passed Linux and Windows jobs. PR-specific SHA-02, full CBlockHeader, TupleHash and CPU checks also passed.

**Interpretation boundary:** these tests validate reconstruction and residual-map identities. They do not search for two distinct zero-residual free tuples. No r=3 collision is claimed; CL-031 remains OPEN and full CL-007 remains OPEN_NOT_PROVEN.


Execution report: [CL007_ELIMINATION_EXECUTION_REPORT_R1.md](CL007_ELIMINATION_EXECUTION_REPORT_R1.md). Branch-push artifact #16645950969 and post-merge artifact #16646200830 are both recorded with their GitHub digests. CL-033..CL-035 and CL-037 are EXECUTED_PASS; CL-038/039 are EXECUTED_PASS at CI level. Independent mathematical review remains pending.


## CL-007 10,000-sample extended stress check

The 200-sample unittest set is retained as a fast regression layer, not as a sufficiency claim. The Python research workflow now also executes `cl007_elimination.py --samples 10000 --seed 20261210`. The script performs 10,000 iterations separately for r=1, r=2 and r=3: 30,000 known-preimage reconstructions, 30,000 arbitrary target/free-word cases and 60,000 residual checks in total. See [CL007_ELIMINATION_10K_STRESS_PROTOCOL_R1.md](CL007_ELIMINATION_10K_STRESS_PROTOCOL_R1.md). This is finite implementation stress testing, not a universal proof or collision search. The 10k workflow step is now executed: branch-push run #49043850408, PR run #49044005750 and post-merge master run #49044085971 all report AUDIT: PASS.


The 10k stress protocol is now executed: [run #49043850408](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49043850408) reported r=1/2/3 each with 10,000/10,000 known-preimage reconstructions, 10,000/10,000 eliminated-tail checks and 20,000/20,000 residual checks; overall AUDIT: PASS. Full unittest discovery was 113/113 PASS. CPU smoke #49043850437 passed Linux and Windows. See the [10k stress protocol](CL007_ELIMINATION_10K_STRESS_PROTOCOL_R1.md). CL-040 is EXECUTED_PASS; independent review remains pending.



Post-merge verification after PR #92: master Python [#49044085971](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49044085971) and CPU [#49044086054](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49044086054) both SUCCESS on master 40c30a901a177448a9b78e2db9503090055baa8c. The Python run repeated 113/113 unittest PASS and the 10k-per-depth audit PASS at r=1,2,3. The post-merge ISR01 artifact is #16645379392 (15,753 bytes; GitHub digest sha256:19ae9bcada0979050612186b01c8bab12a9c2ba1be4a83561468bac0cd7aa178).


## Finite-state preimage-fiber reference model R1

- Implementation: `04_IMPLEMENTATIONS/Python/finite_fiber.py`.
- Demo: `04_IMPLEMENTATIONS/Python/finite_fiber_demo.py`.
- Test module: `test_finite_fiber.py` (13 local unit tests passed; PR #97 Python Actions #49047311795 and post-merge master #49047389110 both SUCCESS, 126/126 unittest tests including the 13 new tests).
- Exact toy map: \(X=\mathbb Z_3\times\mathbb Z_3\), \(F(a,b)=(a+b)\bmod 3\). All nine states are enumerated and grouped into the three complete fibers.
- The model demonstrates that the two source coordinates may each be ambiguous while their observed modular sum is unique. It also tests injectivity, many-to-one collision witnesses, inconsistent observations, and input validation.
- PR CPU run #49047311789 and post-merge master run #49047389160 passed both Linux/GCC and Windows/MSVC jobs. The PR SHA-02 #49047311770, full CBlockHeader #49047311753 and TupleHash #49047311778 checks also passed.
- The CL-007 10k audit remained PASS for r=1,2,3 in PR and master Python runs. This is an exhaustive reference oracle for explicit finite domains, not an SMT solver, not a SHA-256 model, and not evidence for CL-007. The backend does not emit UNKNOWN because it does not truncate or time out; future incomplete solver runs must preserve UNKNOWN.
- Full model contract and limitations: [FINITE_STATE_FIBER_REFERENCE_MODEL_R1.md](FINITE_STATE_FIBER_REFERENCE_MODEL_R1.md).


## Z3 finite-fiber adapter R1 — CI dependency correction

- Solver adapter: 04_IMPLEMENTATIONS/Python/finite_fiber_z3.py.
- Demo: 04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py.
- Tests: 05_VALIDATION/test_finite_fiber_z3.py.
- Exact reference comparison: 04_IMPLEMENTATIONS/Python/finite_fiber.py.
- Model and reproducibility specification: 05_VALIDATION/FINITE_FIBER_Z3_ADAPTER_R1.md.
- Solver package is pinned to z3-solver==5.5.0.0 in .github/workflows/python-research-tests.yml.
- The adapter enumerates every satisfying model using blocking clauses; it returns complete SAT/UNSAT only after solver enumeration finishes. A timeout or solver UNKNOWN is preserved as UNKNOWN, with partial models marked incomplete.
- Property uniqueness is a separate two-state query: feasibility SAT plus ambiguity-query UNSAT means UNIQUE; SAT produces a witness pair; UNKNOWN stays UNKNOWN.
- Global injectivity is checked by searching for two distinct domain states with equal outputs. Every SAT witness is recomputed through the Python forward function.
- The full solver fibers are compared to the full exhaustive oracle, with an explicit check that both use the same complete Cartesian-product domain.
- This is integer arithmetic over the Z3 toy model, not a 32-bit SHA-256 bit-vector encoding. CL-007 remains outside this implementation.

**Preserved technical failure:** PR #99 master Python Actions run [#49048724111](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49048724111) failed during unittest import with ModuleNotFoundError: No module named z3. 127 tests were attempted; no Z3 query ran. Classification: TECHNICAL_FAILURE, not a mathematical or cryptographic negative result. The corrected workflow pins z3-solver==5.5.0.0 and adds a dedicated demo step.

**Corrected validation — PASS:** PR #100 Python run [#49049104264](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049104264) and post-merge master Python run [#49049108921](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49049108921) both passed 138/138 unittest tests, including all 12 Z3 adapter tests. The Z3 demo and CL-007 10k-per-depth audit passed in both runs. PR CPU #49049104245 and master CPU #49049108847 passed Linux/GCC and Windows/MSVC. PR SHA-02 #49049104205, CBlockHeader #49049104222 and TupleHash #49049104253 all passed.

The full preimage sets matched the exhaustive oracle for observations (0), (1), (2) and the empty-fiber observation (9). For y=(1), the properties a and b were AMBIGUOUS and (a+b) mod 3 was UNIQUE. The toy map was NONINJECTIVE with a verified toy collision witness. These are finite toy-model results only, not CL-007 results. Independent review remains pending.


## CL-007 exact 32-bit bit-vector forward model R1 — PR AND MASTER CI PASS

- Implementation: 04_IMPLEMENTATIONS/Python/cl007_bitvector.py.
- Demo: 04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py.
- Tests: 05_VALIDATION/test_cl007_bitvector.py (9 new tests; included in 147-test suite).
- Python reference: 04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py.
- Specification: 05_VALIDATION/CL007_BITVECTOR_MODEL_R1.md.
- Exact model: fixed W and SHA-256 K; all chaining-state words, additions, Boolean operations, rotations and feed-forward use 32-bit Z3 bit-vectors. Round count supported: 1..64.
- PR Python Actions #49050227988: SUCCESS, 147/147 tests (1.445 s).
- Post-merge master Python Actions #49050310446: SUCCESS, 147/147 tests (1.384 s).
- PR and master demo output: Z3 5.5.0; forward equivalence PASS at r=1,2,3 (6 deterministic states each) and r=64 (2 deterministic states).
- Archived r=1/r=2 pair formula checks both PASS. The known alternate state was pinned in each query, so these checks validate formula acceptance and witness recompression; they are not unconstrained solver discoveries.
- r=1 executed formula SHA-256: b3a09ec3dbd1a7f256f628295ef739ae8d4110674861d6ab7f30c6f2822e3995.
- r=2 executed formula SHA-256: 1e3557aee32c90cda6a7f6acd1d1d7dee3d64f8fac026ae17940e3d390835d53.
- PR CPU #49050228145 and master CPU #49050310448 passed Linux/GCC and Windows/MSVC. PR SHA-02 #49050227990, CBlockHeader #49050228029 and TupleHash #49050228043 passed.
- The CL-007 10k stress audit remained PASS at r=1,2,3 in both Python runs.
- The r=3 T3-constrained query and the unrestricted full 64-round two-state fixed-schedule query were subsequently executed; both returned UNKNOWN/timeout. No r=3 collision or 64-round injectivity result is established. See `CL007_64R_GLOBAL_QUERY_RESULTS_R1.md`.
- Full execution logs and source URLs: 05_VALIDATION/CL007_BITVECTOR_MODEL_R1.md.
- Scope boundary: W is concrete and fixed; no message-schedule expansion. This is free-start compression, not a SHA-256 digest/message collision. No unconstrained CL-007 alternate-preimage query has been executed. No r=3 collision or 64-round injectivity result is established. Independent review remains pending.


## CL-007 differential, r=3 and global 64-round validation — r=1/r=2 witnesses; r=3 and 64r UNKNOWN

- Implementations: `04_IMPLEMENTATIONS/Python/cl007_differential.py` and `04_IMPLEMENTATIONS/Python/cl007_bidirectional.py`.
- Tests: `test_cl007_differential_bidirectional.py`, automatically selected by existing unittest discovery.
- Protocol and limits: `CL007_DIFFERENTIAL_BIDIRECTIONAL_R1.md`.
- Executed result vectors, formula SHA-256 values, timings and direct/bidirectional UNKNOWN controls: `CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`. Exact query formulae and JSON results are now preserved in a 90-day GitHub Actions artifact.
- Checks cover modular versus XOR differences, the exact additive differential identity, T3 parameter recovery, symbolic fixed-schedule forward/inverse round trips and midpoint formula acceptance.
- The unpinned r=1/r=2 T3 differential search produced collision witnesses for fixed padded-abc W/K; both passed an independent Python round implementation and the Z3 BitVec forward model. See canonical run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237), which passed 159 tests and uploaded the exact formula archive [#16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326).
- Post-merge master run [#49054641895](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895) repeated the search and found a second distinct r=2 witness (4,805.499 ms); both r=2 pairs passed independent Python-round and BitVec forward checks. Master CPU [#49054641750](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641750) passed Linux/GCC and Windows/MSVC. The six-formula master archive [#16650694181](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895/artifacts/16650694181) passed local formula-hash and ZIP-digest verification.
- The canonical push Python run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237) passed 159 tests, including the Boolean derivative and witness regression. Direct fixed-target and bidirectional midpoint queries returned UNKNOWN/timeouts, not UNSAT. Subsequent r=3 T3-constrained and unrestricted 64-round queries were executed under PR #112/#114 and returned UNKNOWN/timeouts; neither a collision nor UNSAT result was obtained. Independent mathematical review remains pending.


## CL-007 complete fixed-schedule 64-round two-state query — PR #114

- Preregistration: [CL007_64R_GLOBAL_QUERY_PREREGISTRATION_R1.md](CL007_64R_GLOBAL_QUERY_PREREGISTRATION_R1.md).
- Execution report: [CL007_64R_GLOBAL_QUERY_EXECUTION_REPORT_R1.md](CL007_64R_GLOBAL_QUERY_EXECUTION_REPORT_R1.md).
- Consolidated PR #112/#114 execution matrix, exact formula hashes and verified artifacts: [CL007_64R_GLOBAL_QUERY_RESULTS_R1.md](CL007_64R_GLOBAL_QUERY_RESULTS_R1.md).
- Implementation: `04_IMPLEMENTATIONS/Python/cl007_global_injectivity.py`; runner: `04_IMPLEMENTATIONS/Python/cl007_64r_injectivity_demo.py`; tests: `test_cl007_global_injectivity.py`.
- Master Python Actions [#49060351343](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343): SUCCESS; 164 unittest tests passed. The full 512-bit, unrestricted two-state query for the one fixed padded-abc schedule returned UNKNOWN/timeout at 60 seconds (Z3 5.5.0; `complete_domain_query=true`).
- Archive [#16653129787](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129787): 111,688 bytes; ZIP SHA-256 `26d8774024587b30e0cd79243b96afa919b5c0c0bcc30382a88158a9a1920a16`, independently recomputed. The 719,331-byte SMT-LIB formula SHA-256 is `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`, independently recomputed and matched to JSON/manifest.
- The same run's r=3 T3 differential query also returned UNKNOWN/timeout at 60 seconds; no r=3 collision witness was produced. Formula archive: [#16653129589](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129589).
- CPU Actions [#49060351320](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351320) passed Linux/GCC and Windows/MSVC build/smoke jobs.
- Workflow success records successful execution and upload, not a mathematical proof. CL-007 remains OPEN_NOT_PROVEN; independent review remains pending.


## Latest post-PR #115 master push rerun

- Python [#49061454241](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241) SUCCESS (164 tests; BitVec audit; 10k-per-depth elimination stress; pytest groups 47/14/12/6); CPU [#49061453961](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061453961) SUCCESS (Linux/GCC + Windows/MSVC).
- r=3 T3 query UNKNOWN/timeout 60,012.554 ms; full unrestricted 64-round query UNKNOWN/timeout 64,371.706 ms, `complete_domain_query=true`, formula SHA `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- Global 64r archive #16653882382 ZIP SHA `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`; downloaded hash and formula digest matched. ISR01 #16653408637 ZIP SHA `f6f6c49183694b9a64e322a4bd6fbb96c96acaec13dfdfb812bbfee5fff9a657`; 8/8 manifest-listed files and 192 trace records.
- UNKNOWN remains inconclusive; CL-007 is OPEN_NOT_PROVEN.


## Latest post-PR #118 master push rerun

- Python [#49063317620](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317620) SUCCESS: 164 unittest tests; scalar–tensor 47, GI dimensional 14, CL-007 one-round 12, CL-007 two-round 6 pytest tests all PASS.
- CPU [#49063317588](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317588) SUCCESS on Linux/GCC and Windows/MSVC.
- CL-007 elimination audit: r=1/r=2/r=3 each 10,000/10,000 reconstruction, 10,000/10,000 eliminated-tail and 20,000/20,000 residual checks PASS.
- Differential search: r=1 collision witness at 40.818 ms; r=2 collision witness at 5,933.570 ms. Both passed independent Python round and Z3 BitVec forward checks.
- r=3 T3 query UNKNOWN/timeout at 60,013.015 ms; no r=3 witness and no UNSAT result.
- Full unrestricted 64-round query UNKNOWN/timeout at 64,861.136 ms, `complete_domain_query=true`, formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- Artifact IDs: differential #16655295495; full64 #16655335732; ISR01 #16654289516. GitHub artifact API digests are recorded in the execution report and command log; this synchronization does not claim a fresh local rehash.
- The separate finite-state toy adapter's `GLOBAL INJECTIVITY: NONINJECTIVE` output is not the CL-007 full 64-round result. CL-007 remains OPEN_NOT_PROVEN.


## Mandatory research-cycle testing and preregistration — R1

All new research iterations follow the complete cycle:

Adat → Mintázat → Modell → Teszt → Kritika → Új Mintázat (újraértelmezés) → Finomítás → Újabb Teszt → Új modell.

- The **initial Test** is executed before critique/refinement. Differential tests, cross-implementation comparisons and authoritative-reference checks belong here whenever applicable, together with boundary, invalid-input, property and regression checks.
- After reinterpretation and refinement, the candidate receives a separately identified **Newer Test**. Repeat applicable differential and regression checks, then test on previously unused holdout or external data where data-driven confirmation is claimed.
- Development/refinement, iterative-validation and post-refinement holdout data require stable IDs and provenance. A holdout used to refine a later model is consumed; a subsequent confirmatory cycle must reserve fresh evidence. Byte hashes alone do not prove statistical independence.
- For formal mathematical/exhaustive work where empirical partitions do not apply, the preregistration must justify NOT_APPLICABLE and identify substitute controls: independent derivation, independent implementation, exact domain/exhaustive check, alternate oracle/encoding or boundary tests.
- Every new experiment, including exploratory work, requires a completed pre-execution record from docs/EXPERIMENT_TEMPLATE.md. Exploratory means NOT_CONFIRMATORY, not exempt from preregistration.
- Each material claim and model version must link to the central graph in 11_EVIDENCE_GRAPH/. CI checks graph CSV integrity and, when research artifacts change, validates the referenced preregistration and graph-node IDs.

The process mathematics and immutable-lineage/data-leakage invariants are specified in ../00_COMMAND/RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md. CI completeness is a structural check; it does not certify scientific validity or independent review.


## CL-007 full 64-round global two-state query — 5-minute timeout repeat

- **Preregistration:** CL007_64R_GLOBAL_QUERY_5MIN_PREREGISTRATION_R1.md; experiment ID ARAKR-CL007-64R-GLOBAL-5MIN-20261213.
- **Execution report:** CL007_64R_GLOBAL_QUERY_5MIN_EXECUTION_REPORT_R1.md.
- **Run:** Python research test suite [#49152680714](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714), job #151202939496; source revision 1ea525d3ffd3a69255bc821737410bd9ebaf7aa8. The Python workflow and CPU build/smoke workflow #49152680707 both SUCCESS.
- **Frozen model:** 64 rounds; one full padded-abc schedule; 512 unconstrained symbolic bits (H1 and unrestricted nonzero Delta); no T3 restriction. Only the Z3 timeout changed from 60,000 to 300,000 ms.
- **Result:** UNKNOWN / reason_unknown=timeout; elapsed_ms=304267.892; timeout_ms=300000; complete_domain_query=true; Z3 5.5.0. No SAT witness and no UNSAT proof.
- **Formula identity:** 719,331-byte SMT-LIB; SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa. It is byte-identical by digest to the 60-second baseline formula.
- **Artifact:** [#16692358980](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714/artifacts/16692358980), 111,689 bytes; ZIP SHA-256 2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4. ZIP and formula hashes were downloaded/recomputed locally and match GitHub plus manifest/JSON.
- **Workflow validation:** 187 unittest tests PASS; BitVec model audit PASS; 10k-per-depth r=1,2,3 elimination audit PASS; focused pytest groups 47/14/12/6 PASS; CPU build/smoke PASS.
- **Interpretation:** timeout is INCONCLUSIVE, not UNSAT. The additional four minutes of solver budget did not resolve the fixed-schedule query. CL-007 remains OPEN_NOT_PROVEN; independent mathematical review remains pending.

## CL-007 unified preimage-fiber architecture — R1 (Kapitány authorization, 2026-12-13)

Implementation and validation paths on the dedicated research branch:

- 04_IMPLEMENTATIONS/Python/solver_result.py — shared ZERO / UNIQUE / MULTIPLE / UNKNOWN target-fiber contract and BIJECTIVE / NON_BIJECTIVE / UNKNOWN global contract.
- 04_IMPLEMENTATIONS/Python/cl007_fixed_point_tracker.py — computes H*_r = P_r^-1(0), verifies forward equations, tracks r=0..64 and compares schedules.
- 04_IMPLEMENTATIONS/Python/cl007_structure_analyzer.py — first- and higher-order Boolean finite differences, sparse one-bit influence rows, and distinct modular/XOR differences.
- 04_IMPLEMENTATIONS/Python/cl007_bijectivity_search.py — same-target direct and midpoint query comparison, fixed-point fiber search, r=3 fiber adapter and complete global-query adapter.
- 04_IMPLEMENTATIONS/Python/cl007_r3_residual_search.py — exact BitVec(32) reconstruction of G3 and a 96-symbolic-bit query excluding one known root.
- Tests: test_solver_result.py, test_cl007_fixed_point_tracker.py, test_cl007_structure_analyzer.py, test_cl007_bijectivity_search.py, test_cl007_r3_residual_search.py.

The r=3 experiment is preregistered in CL007_R3_FIXED_TARGET_FIBER_PREREGISTRATION_R1.md. Its target is C3(0) under the padded-abc schedule prefix. SAT would prove a second preimage for that target; UNSAT would prove uniqueness only for that target; UNKNOWN remains inconclusive. This does not resolve global r=3 injectivity.

The two-way midpoint formulation is exact but no speedup is presumed. Local finite differences are structural diagnostics, not a proof of injectivity. Fixed-point uniqueness is not compression injectivity. Existing r=64 5-minute UNKNOWN result remains unchanged until a separately justified strategy is tested.

## CL-007 unified-fiber validation — run #49164341506

- Python workflow: SUCCESS; 212 unit tests in 2.106 s, OK. The finite-fiber Z3 demo and BitVec forward audit passed.
- CPU workflow: #49164341610 SUCCESS (Linux/GCC; Windows/MSVC).
- Fixed-point tracker: r=0..64 test family passed; each point is forward-verified for its own round-depth map.
- Differential structure analyzer: first/higher Boolean differences and full 256-input-bit influence profile tests passed.
- Two-way adapter: archived r1 alternate witness was pinned in both formulas for a regression control; the unpinned target-specific controls remained UNKNOWN and were not misclassified.
- New r1/r2 T3 collision pairs were independently recomputed through the separate Python round path and Z3 BitVec model. r3 T3 query remained UNKNOWN/timeout at 60 s.
- Full r64 unrestricted pair-domain query returned UNKNOWN/timeout at 64,280.412 ms; formula hash unchanged from baseline.
- Differential, global r64 and ISR01 trace ZIPs all passed local SHA-256 verification against GitHub artifact digests.
- The preregistered r3 96-bit fixed-target solver query was skipped because the commit did not carry the one-time experiment marker. Unit model-equivalence tests passed, but the confirmatory solver run remains pending.
