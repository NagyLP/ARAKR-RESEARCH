# ARAKR Research Roadmap R1

**Status snapshot:** 2026-12-13 (Europe/Budapest)  
**Documentation / verification base for this update:** `d75391906a11ea7a607f6fb690bbd10a53ca7436` (post-PR #118); **last source-bearing baseline:** `fba7bb38c50394d6760ba5377a8fc0558107deca` (PR #114).  
**Authority:** Kapitány retains all phase-opening and final-architecture decisions.

## Purpose and status semantics

This roadmap restores a single, durable index for five longer-horizon research directions that are easy to overlook when the repository dashboard focuses on the better-instrumented SHA-02, TupleHash, GI recurrence, and CPU timing work.

**None of the five tracks below was deleted.** They remain distinct research directions. Their percentages are approximate scoped work-package estimates copied from the repository dashboard, not confidence scores, security levels, probability of success, or production-readiness measures.

## Status overview

| Research direction | Estimate | What exists now | Main missing gate |
|---|---:|---|---|
| Direct oscillator / PLL phase-noise research | **5%** | Explicitly separated from execution-time jitter and DVFS telemetry as a physical-source hypothesis | Hardware/instrument access, calibrated reference, measurement protocol, phase-noise data, source-specific entropy assessment |
| AI model-weight integrity fingerprint | **20%** | Architecture and canonical-serialization requirements; tested TupleHash primitive available | Frozen canonical schema, format-aware parser, actual checkpoint fingerprint, signed provenance, independent parser |
| AI-generated cryptographic parameters | **10%** | Research direction and review criteria; separated from model-weight fingerprinting | Defined construction target and threat model, fixed public candidate set, structural tests, independent cryptanalysis |
| GI-WIDEPIPE / GI-ULTRAPIPE | **5%** | Conceptual targets only: GI-WIDEPIPE-1024 (2048-bit internal state / 1024-bit output) and GI-ULTRAPIPE (4096-bit state / 2048-bit output) | Complete public construction, security model, proof/analysis, reference implementation, independent review |
| Integrated AI–GI–CRYPTO architecture | **10%** | Layer responsibilities and independence principles documented in MASTER-R1 traceability | Versioned interfaces, data contracts, canonical state representation, end-to-end integration, independent review |

## Track definitions and next gates

### 1. Direct oscillator / PLL phase-noise research — 5%

This is **not the same experiment** as the current RDTSCP CPU timing probe.

- RDTSCP records timestamp-counter deltas around a software workload.
- CPU execution-time jitter records timing variability while operations execute.
- Direct oscillator / PLL phase-noise research requires a measurement path that observes an oscillator or clock signal using calibrated external instrumentation.
- DVFS, APERF/MPERF and operating-system frequency telemetry are explanatory measurements; they are not direct phase-noise measurements and are not entropy estimates.

**Next gate:** write a hardware/instrument requirements note before buying or claiming any measurement. Identify the observable signal, reference clock, instrument calibration, bandwidth, sampling configuration, environmental variables, repeatability plan and uncertainty budget. Only after data exists should a source-specific entropy assessment be considered.

**Current boundary:** no calibrated phase-noise measurement and no ARAKR entropy claim are recorded.

### 2. AI model-weight integrity fingerprint — 20%

The current design is:

`model artifacts → format-aware parser → canonical manifest → canonical tensor byte stream → TupleHash/SHAKE digest → authenticated provenance`

The TupleHash primitive exists and has tests, but it does not define the model serialization schema.

**Next gates:**
1. Select one supported checkpoint container and exact version as the first target.
2. Freeze canonical rules for tensor ordering, names, shapes, dtypes, byte order, quantization, NaN payloads, signed zero, sparse layouts, tokenizer/configuration, adapters and external assets.
3. Implement a format-aware parser and deterministic canonical byte stream.
4. Fingerprint a real, legally available test checkpoint and preserve the input artifact digest.
5. Reproduce the result with an independent parser or second implementation.
6. Bind the fingerprint to signed provenance if publisher authenticity is required.

**Current boundary:** no real checkpoint has been canonically serialized or fingerprinted. A digest identifies content; it does not, by itself, prove who published it.

### 3. AI-generated cryptographic parameters — 10%

This is distinct from hashing model weights. The AI system may propose public candidates such as S-boxes, permutations or round constants; the candidate is only a research input.

**Next gates:**
1. Define the target primitive and threat model before generating candidates.
2. Publish the generator, version, constraints, deterministic seed and fixed candidate set.
3. Run structural checks (for example bijectivity where required, algebraic degree, differential/linear properties, cycle structure and implementation constraints as applicable to the primitive).
4. Submit surviving candidates to independent cryptanalysis.
5. Preserve rejected candidates and attack results; do not silently select only favorable outcomes.

**Current boundary:** no accepted parameter set, complete cipher specification or independent security result exists. AI-generated candidates must not control live cryptographic behavior.

### 4. GI-WIDEPIPE / GI-ULTRAPIPE — 5%

These are long-horizon custom-cryptography targets, not implemented algorithms.

**Next gates:**
1. Choose one construction target; do not develop both in parallel at this stage.
2. Define the primitive type, state transition, padding/encoding, output function, domain separation and keying model (if any).
3. State the attacker model and concrete security goals.
4. Analyze generic attacks, differential/linear structure, internal-state recovery, indifferentiability or other relevant construction-specific properties.
5. Implement a transparent reference version and fixed test vectors.
6. Require external cryptanalytic review before any security claim.

**Current boundary:** state width and output width alone do not establish collision resistance, preimage resistance or security strength. Neither target has a complete public specification or proof.

### 5. Integrated AI–GI–CRYPTO architecture — 10%

The architecture is currently a separation-of-responsibilities proposal:

- **AI layer:** research assistance, pattern analysis and candidate/hypothesis generation.
- **GI/mathematical layer:** explicit state definitions, units, recurrence laws, stability analysis and deterministic state representation.
- **Cryptographic layer:** deterministic, publicly specified hash and integrity operations with canonical inputs.

**Next gates:**
1. Version each layer's input/output schema.
2. Define trust boundaries, provenance, error handling and reproducibility requirements.
3. Make the cryptographic layer deterministic and independent of AI runtime decisions.
4. Do not treat model weights or public fingerprints as entropy or secret keys.
5. Integrate only already-tested module interfaces; preserve separate evidence and validation for each layer.
6. Run an end-to-end reproducibility test and an independent architecture review.

**Current boundary:** there is no versioned interface, common data contract or end-to-end running system. The integrated architecture is not accepted as final.

## Recommended execution order

This is a technical recommendation, not an authorization to open a locked phase.

| Priority | Work | Reason | Exit criterion |
|---:|---|---|---|
| 0 | Close or progress independent review issues #4, #5 and #7 | Existing crypto and GI claims need independent scrutiny before more features accumulate | Separate review reports with reproducible findings; issues remain open until accepted |
| 1 | Build AI model-fingerprint MVP for one checkpoint format | Best near-term path to a concrete, testable integrity tool using an existing hash primitive | Frozen schema v0.1, real checkpoint report, repeatable independent parse |
| 2 | Run controlled CPU timing experiments on target hardware | Converts instrumentation from smoke-tested scaffolding into actual measurement evidence | Raw CSV + metadata + repeated sessions + analysis; no entropy claim without source assessment |
| 3 | Close the original GI source and dimensional specification | The current scalar/candidate results cannot substitute for the incomplete full model | Recovered source definitions, units, state domains, time indexing and a closed recurrence |
| 4 | Run AI-parameter generation as a bounded experiment; select one WidePipe target only after a threat model exists | Avoids speculative custom-crypto implementation without a falsifiable security target | Fixed public candidate set or complete primitive specification, then independent cryptanalysis |
| 5 | Integrate AI–GI–CRYPTO only after module contracts stabilize | Prevents architecture integration from hiding incomplete components | Versioned contracts, end-to-end reproducibility, independent review |
| 6 | Pursue direct oscillator/PLL measurements only with suitable instrumentation | Requires a distinct physical measurement setup and calibration | Calibrated phase-noise dataset and documented uncertainty |

## Dependencies and non-equivalences

- TupleHash availability does not imply that model fingerprinting is implemented; canonical serialization is still a separate dependency.
- AI-generated cryptographic parameters are not the same as AI model-weight fingerprints.
- CPU execution-time jitter is not direct oscillator/PLL phase noise.
- A timestamp counter is not automatically a live core-frequency or PLL-phase measurement.
- GI-WIDEPIPE / GI-ULTRAPIPE output widths do not prove their security.
- The integrated AI–GI–CRYPTO architecture cannot be called operational until independently defined module interfaces and an end-to-end test exist.

## Governance

All work described here remains research preparation under existing controls. SHA-03 remains LOCKED, ARAKR training remains LOCKED, and final architecture acceptance remains reserved to the Kapitány. This roadmap does not change any phase lock or authorize a new agent.


## 6. General reconstruction and identifiability analysis — EXHAUSTIVE REFERENCE + Z3 TOY ADAPTER + CL-007 BIT-VECTOR FORWARD MODEL IMPLEMENTED; PR/MASTER CI PASS

**Proposal:** [ARAKR-PROP-IDENT-001](ARAKR_IDENTIFIABILITY_ANALYZER_R1.md).

This is a cross-cutting mathematical method, not a new cryptographic primitive. It formalizes the difference between:
- finding one state compatible with an observation;
- enumerating the full preimage fiber;
- determining whether a selected state coordinate or derived property is constant over that fiber.

For a fixed observation y, a property phi is uniquely recoverable exactly when phi has the same value for every x satisfying F(x)=y. The ambiguity query searches for two compatible states x1,x2 with phi(x1) != phi(x2). A witness proves ambiguity; an UNSAT result plus nonempty-fiber evidence proves uniqueness for that property and that observation; timeout/unknown remains UNKNOWN.

**CL-007 application:** the current elimination parameterization gives H_C(x) and a reduced map G_(r,C)(x). The zero-residual set S_(r,C) defines the preimage fiber. Per-word recovery is decided by whether each coordinate's value is constant over S_(r,C). A fixed-target collision requires two distinct zero-residual tuples for the same C.

**Current status:**
- The exhaustive finite-domain reference and Z3 integer toy adapter are implemented; PR #100 and post-merge master CI passed 138/138 tests (runs #49049104264 and #49049108921).
- The exact 32-bit Z3 BitVec forward model for fixed-W/K CL-007 compression rounds r=1..64 is implemented in 04_IMPLEMENTATIONS/Python/cl007_bitvector.py.
- PR #102 Python Actions #49050227988 and post-merge master #49050310446 both passed 147/147 tests. The demo passed deterministic Python/BitVec forward equivalence at r=1,2,3 (six states each) and r=64 (two states).
- Archived r=1/r=2 collision pairs passed through both forward implementations and as pinned alternate-preimage query witnesses. These tests accept known witnesses; they are not unconstrained solver discoveries.
- PR CPU #49050228145 and master CPU #49050310448 passed Linux/GCC and Windows/MSVC.
- The PR #99 missing-dependency failure #49048724111 remains TECHNICAL_FAILURE, not scientific evidence.
- Independent mathematical review remains pending.

**Next gates:**
1. Independent review of the Python/BitVec forward equivalence and query semantics.
2. Execute unconstrained r=1/r=2 fixed-target alternate-preimage queries, preserving SAT/UNSAT/UNKNOWN and independently recompressing any witness.
3. After the model/witness gates, run the r=3 fixed-target two-state query for the fixed schedule.
4. Independently validate the full 64-round formula before any 64-round global two-state injectivity query.

**Updated execution status (2026-12-13):** the r=3 T3-constrained fixed-abc search ran on PR #112/#114 and master with 60 s limits; all runs returned UNKNOWN/timeout, with no collision witness or UNSAT result. The full unrestricted 64-round two-state fixed-abc query (512 symbolic bits; no T3 restriction) ran on PR #114 and master and returned UNKNOWN/timeout with `complete_domain_query=true`. Neither result decides 64-round injectivity. CL-031 and full CL-007 remain OPEN / NOT PROVEN.


## 7. CL-007 differential and bidirectional engine

Proposal: `CL007_DIFFERENTIAL_BIDIRECTIONAL_SEARCH_R1.md`.

The work separates four exact representations:
- additive modular difference in (Z/2^32 Z)^8, used by T3;
- one-bit Boolean derivative D_(j,k)F(H)=F(H) XOR F(H XOR e_(j,k)), measured for both P_r and C_r;
- general XOR/Boolean difference between two states, distinct from modular subtraction;
- bidirectional midpoint equality for the fixed-W/K working-state permutation.

The exact compression collision identity is (P_r(H+\Delta)-P_r(H)=-\Delta). The existing T3 subgroup is used as a necessary difference restriction only for r=1,2,3. An SMT SAT witness must pass full Python recompression. An UNSAT result is scoped to the exact schedule, round count and formula; UNKNOWN remains UNKNOWN.

The forward/backward midpoint model is (P_{0:m}(H)=P_{m:r}^{-1}(C-H)). It is an exact formula split, not an assumed complexity improvement: both halves depend on H. Compare solver runtimes and formula sizes against the direct forward model before making any performance claim.

New code:
- `04_IMPLEMENTATIONS/Python/cl007_differential.py`
- `04_IMPLEMENTATIONS/Python/cl007_bidirectional.py`

New validation:
- `05_VALIDATION/test_cl007_differential_bidirectional.py`
- `05_VALIDATION/CL007_DIFFERENTIAL_BIDIRECTIONAL_R1.md`
- `05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`

The experiment runner archives every SMT-LIB query, JSON result, exact schedule and K constants under `build/cl007-differential-results/`, uploaded by GitHub Actions as a 90-day artifact.

**Executed status:** the unpinned T3 differential solver found a free-start compression collision at r=1 (30.428 ms) and r=2 (4,084.922 ms) for the fixed padded-`abc` schedule. Both witnesses passed the independent `sha256_round_inverse.py` Python round path and the `cl007_bitvector.py` Z3 BitVec forward model. See `05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md` and Actions canonical run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237); exact formula archive [#16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326). The post-merge master run [#49054641895](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895) repeated the r=1 witness and produced a second distinct r=2 collision pair (4,805.499 ms), independently forward-verified; master CPU [#49054641750](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641750) passed. The master SMT artifact [#16650694181](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895/artifacts/16650694181) has verified formula hashes and ZIP digest.

Direct fixed-target and bidirectional midpoint queries returned UNKNOWN after 10-second limits; these are not UNSAT results. The bidirectional midpoint is an exact formula split, not a proven MITM speedup. The canonical Boolean-derivative and collision-witness regression suite passed 159 tests at run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237). Subsequent r=3 T3-constrained and complete 64-round global two-state queries ran under PR #112/#114; both returned UNKNOWN/timeouts, not UNSAT. Independent review of T1–T5 and the new query semantics remains pending.

## 7.1 CL-007 r=3 and full 64-round execution — 2026-12-13

The T3-constrained r=3 collision question has been executed with a 60 s timeout on PR #112, PR #114 and post-merge master. All statuses were UNKNOWN/timeout; no collision witness or UNSAT result was obtained.

A separate complete-domain 64-round two-state query was added and preregistered. The model uses an arbitrary 256-bit H1 and arbitrary nonzero 256-bit Delta, H2=H1+Delta, over the complete fixed padded-abc W/K schedule. It does not impose T3. PR #114 run #49059829595 returned UNKNOWN after 64,885.156 ms; post-merge master #49060351343 returned UNKNOWN after 65,063.122 ms. Both have `complete_domain_query=true` and the same exact formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.

This does not prove or disprove injectivity. It is a bounded solver timeout, not an UNSAT result. The fixed-schedule 64-round question remains OPEN / NOT PROVEN. Exact details are in `05_VALIDATION/CL007_64R_GLOBAL_QUERY_RESULTS_R1.md`.


## 7.4 PR #115 post-merge master push rerun

Post-PR #115 master push Python #49061454241 SUCCESS (164 tests, BitVec audit, 10k elimination stress, targeted pytest groups 47/14/12/6); CPU #49061453961 SUCCESS (Linux/GCC and Windows/MSVC). The r=3 T3 query remained UNKNOWN/timeout at 60,012.554 ms. The full unrestricted 64-round fixed padded-abc two-state query remained UNKNOWN/timeout at 64,371.706 ms with `complete_domain_query=true` and formula SHA `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`. The master archive #16653882382 ZIP SHA is `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`. These are reproducible INCONCLUSIVE results; CL-007 remains OPEN_NOT_PROVEN.


## 7.5 PR #118 post-merge master rerun — 2026-12-13

The post-PR #118 master snapshot is documentation commit
`d75391906a11ea7a607f6fb690bbd10a53ca7436`; the last source-bearing CL-007
implementation remains PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`.

- Python Actions #49063317620 SUCCESS: 164 unittest tests; explicit pytest groups 47/14/12/6 PASS.
- CPU Actions #49063317588 SUCCESS (Linux/GCC and Windows/MSVC).
- The r=1 and r=2 free-start fixed padded-abc differential searches found collision witnesses at 40.818 ms and 5,933.570 ms; both passed the independent Python round implementation and Z3 BitVec forward model.
- The r=3 T3-constrained query returned UNKNOWN/timeout at 60,013.015 ms; it produced neither a collision witness nor UNSAT.
- The complete unrestricted 64-round two-state query returned UNKNOWN/timeout at 64,861.136 ms, with `complete_domain_query=true` and formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- The three uploaded artifacts are differential #16655295495, global 64r #16655335732 and ISR01 #16654289516. Their GitHub artifact API digests are recorded in the command log and validation reports; no fresh local rehash is claimed.
- The scalar–tensor implementation blocker is closed through PR #73 / Issue #67; its 47-test pytest group passed in this run. This does not close independent review of the wider EFT equations or the original GI model.

These results do not prove full SHA-256 compression injectivity. CL-007 remains
OPEN_NOT_PROVEN; SHA-03 and ARAKR training remain LOCKED.
