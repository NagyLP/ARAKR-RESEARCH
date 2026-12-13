# ARAKR Research

**Project:** Adaptív Rezonancia Alapú Komplex Rendszermodell  
**Repository:** NagyLP/ARAKR-RESEARCH  
**Governance baseline:** MASTER-R1 (2026-12-04)  
**Project lead:** Kapitány  
**Research assistant:** Elsőtiszt / Navigátor  
**Status snapshot:** 2026-12-13 (Europe/Budapest)  
**Master snapshot at start of the CL-007 unified-fiber work:** `fdb5193cb374c444fd8ca3683c11d1fb7648965e` (PR #126; 2026-12-13). The master Python workflow #49159685755 completed SUCCESS before this branch was created. PR #124's five-minute CL-007 64-round query remains archived as UNKNOWN/timeout.  
**Prior master source-bearing revision:** `fba7bb38c50394d6760ba5377a8fc0558107deca` (PR #114; global fixed-schedule 64-round model, runner, tests, preregistration and CI execution). The unified-fiber implementation is being developed separately on `research/cl007-unified-fiber-bijectivity-r1`.  
**PR #122 — lifecycle governance validation:** Research discipline [#49150532040](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532040), Python [#49150532072](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532072), CPU [#49150532102](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532102), SHA-02 CBlockHeader [#49150532047](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532047), SHA-02 Core reference [#49150532100](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532100), TupleHash [#49150532084](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49150532084) — all SUCCESS on PR #122. Post-merge master Python/CPU runs #49151336830 and #49151336868 were queued at this snapshot; no post-merge result is asserted here.


## 1. Purpose

This repository is the version-controlled research archive for ARAKR. It separates
source-backed facts, mathematical derivations, executed tests, independently verified
results, hypotheses, proposed architectures, and open questions.

Working method (mandatory full cycle): **Adat → Mintázat → Modell → Teszt → Kritika → Új Mintázat (újraértelmezés) → Finomítás → Újabb Teszt → Új modell.**

**Mandatory research rules:** `00_COMMAND/RESEARCH_DISCIPLINE_STANDARD_R1.md` and `00_COMMAND/RESEARCH_NEGATIVE_RESULTS_RULE.md`. PRs must use `.github/pull_request_template.md` and pass `.github/workflows/research-discipline.yml`. The sole canonical negative/inconclusive archive is `10_RESEARCH_NEGATIVES/`; no parallel register may be created. The GitHub ruleset still requires administrator configuration before this workflow becomes a non-bypassable merge gate.



## 1.1 Evidence-continuity research lifecycle model

The lifecycle is a versioned research process, not merely a sequence of headings. Each iteration preserves the prior model and its original evidence, explicitly records reinterpretation, and separates the initial Test from the post-refinement Newer Test.

For iteration k:

\[
P_k = \Pi(D_k,A_k),\qquad
M_k=\mathcal{M}(P_k,D_{dev,k};\theta_k)
\]

\[
T_k=\mathcal{E}(M_k,D_{test,k},Q_k),\qquad
C_k=\mathcal{C}(T_k,M_k,P_k,A_k)
\]

\[
P_{k+1}=\mathcal{R}(P_k,C_k,E_{\leq k}),\qquad
M_k^*=\mathcal{F}(M_k,P_{k+1},D_{dev,k};\theta_k,\Delta_k)
\]

\[
T_k^*=\mathcal{E}(M_k^*,D_{holdout,k+1},Q_{k+1}),\qquad
M_{k+1}=\mathcal{V}(M_k^*,T_k^*,G_{k+1})
\]

Here D is the provenance-identified data/evidence set; P is the versioned pattern/interpretation; M is an immutable model version; T is the initial test; C is critique; M* is a refined candidate; T* is its separately identified post-refinement test; and G is the updated evidence graph. The operators are instantiated per research track; these symbols do not claim a universal numeric law or scientific validity.

**Data discipline:** where data partitions apply, development/refinement, iterative validation and post-refinement holdout/external data must have explicit IDs and provenance. The holdout is not used to refine the candidate before its version is frozen. If its result then influences the next refinement, that holdout is consumed and must be replaced for a later confirmatory test. For formal mathematical work, preregister the exact domain and use independent derivations, implementations, oracles and boundary checks as the justified substitute.

**Evidence continuity invariants:**
- Each new model carries its parent model ID/version and references to its original evidence; no prior version or record is overwritten.
- The initial Test occurs before critique/refinement. The Newer Test is separately recorded after refinement.
- Differential/reference tests belong in the initial Test whenever applicable; they are repeated as regression controls after refinement and do not replace fresh holdout evidence.
- A consumed holdout cannot be renamed and reused as fresh data.
- Any accepted claim is bounded by its tested domain, assumptions, inputs, source revision and method. Missing run IDs/checksums are NOT_RECORDED, not inferred.

The formal governance specification is in [RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md](00_COMMAND/RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md). The central traceability graph is indexed at [11_EVIDENCE_GRAPH](11_EVIDENCE_GRAPH/README.md). This lifecycle model is separate from the original ARAKR/GI dynamical equations; it does not replace or reinterpret them.

## 2. Research progress dashboard

Percentages are **approximate work-package completion estimates**, not security scores,
confidence levels, probability of success, or production-readiness measures. Do not
average them into a single project percentage.

| Research direction | Estimate | Current state | Main remaining gate |
|---|---:|---|---|
| SHA-02 Bitcoin Core / SHA-256d / PoW | **82%** | Pinned Core source path, PoW boundaries, Core-internal C1 midstate PASS; 192-round forward trace archived with C++ cross-check | Independent source audit (#7); historic R8 provenance |
| SHA-256 compression structure (CL-007 line) | **45%** | Fixed-W/K round and schedule bijections; unique compression fixed point; verified r=1/r=2 counterexamples; T1–T5; r=1,2,3 elimination; exact 32-bit Z3 BitVec forward model; full-domain fixed padded-abc 64-round two-state query executed, UNKNOWN/timeout and archived; post-PR #120 master run #49142546438 repeated this UNKNOWN result at 64,552.081 ms; r=3 T3 differential query also UNKNOWN/timeout at 60,012.367 ms | Independent proof review; further r=3 and 64-round solver work; full 64-round compression injectivity remains OPEN_NOT_PROVEN |
| SHAKE256 / TupleHash256 | **75%** | Python reference, NIST vectors, tuple boundaries, PyCryptodome 4.7.0 cross-check | Full Keccak-f audit (#4) |
| GI scalar I-branch | **80%** | Exact finite-sum solution, multiplier boundaries, regression tests | Source-dependency validation |
| GI candidate coupled closure | **65%** | Conditional 4x4 matrix and rho(A) > 1 theorem; proof limits documented | Independent review (#5); source-backed closure |
| GI NORMALIZED_VARIANT_R1 (approved operationalization) | **60%** | Kapitány-approved dimensional closure; K0/T0 scales, discrete Luck accumulator, dimensionless gains, K > 0 guard; probe + 14 tests | Stabilization (R2); Jacobian under declared conventions; empirical calibration |
| Original GI full-system model | **30%** | Partial source reconciliation; dimensional/state-space audit | Recover `gamma(t)`, operational H9 mapping, units, time indexing (GI-S01..S09) |
| Scalar–tensor / extended field theory | **25%** | Action-derived sign convention (R2); dimensional ledger with reference scale; velocity-Verlet; 47 tests; legacy runaway preserved as evidence | Metric variation, Lambda, Noether identity, noise law, spatial extension; former Issue #75 was deleted (API 410), no live issue tracks these questions |
| CPU timing-jitter research | **35%** | RDTSCP probe, CSV validator, descriptive analyzer, 12 tests, cross-platform smoke | Target-hardware campaign; source-specific entropy assessment |
| Direct oscillator / PLL phase noise | **5%** | Separate physical-source hypothesis | Calibrated instrumentation and measurement protocol |
| AI model-weight integrity fingerprint | **20%** | Architecture and canonicalization requirements; TupleHash primitive exists | Frozen schema, parser, real checkpoint, signed provenance, independent parser |
| AI-generated cryptographic parameters | **10%** | Direction and review criteria | Threat model, fixed candidate set, independent cryptanalysis |
| GI-WIDEPIPE / GI-ULTRAPIPE | **5%** | Conceptual targets only | Complete public construction, security analysis, implementation |
| Integrated AI–GI–CRYPTO architecture | **10%** | Layer responsibilities documented | Versioned interfaces, end-to-end test, independent review |
| Shared engineering / CI / validation | **85%** | Python + C++ multi-workflow CI; four explicit pytest modules; archive integrity checks | Broader hardware matrix; external review |

**How to read these:** 82% for SHA-02 does not mean production-ready. 75% for TupleHash
does not mean a full Keccak audit. The GI scalar and candidate-closure percentages do not
transfer to the original GI system, which remains incompletely specified.

Longer-horizon tracks are indexed in `09_RESEARCH_PROPOSALS/ARAKR_RESEARCH_ROADMAP_R1.md`.

---

## 3. What is actually completed

### 3.1 SHA-02 — Bitcoin Core v27.0

- Pinned Core source commit `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.
- Genesis header serialization, double-SHA256, displayed hash byte order and PoW integer
  interpretation traced; Python reference reproduces C1, C2, C3.
- Native C++ integration exercises `CBlockHeader::GetHash()`, `HashWriter`, `CSHA256`,
  `SetCompact()`, `CheckProofOfWork()`; PoW boundary and overflow cases tested.
- Core-internal C1 midstate readback executed and passed.
- **192-round forward trace archived** (CSV + JSONL + checksums) with a byte-exact C++
  cross-check. This is 2 blocks for the 80-byte header (128 rounds) plus 1 block for the
  32-byte digest (64 rounds). It is a regenerated deterministic trace, **not** recovery of
  the historic R8 record.

Still open: independent source review (#7); authentic R8 provenance; no full Core node build.

### 3.2 SHA-256 compression structure — the CL-007 line

**Multi-round structural theorems (T1-T5):**

- `L(r) = 2*max(0, 4-r)` output equations are shift-linear with unit coefficients.
- For r <= 3 the preimage problem reduces to a 32*r-bit residual map; at r >= 4 the
  elimination cascade breaks because exact coefficient-2 terms appear in C5 and C8.
- Collision-difference constraints define an additive subgroup of `(Z/(2^32 Z))^8`, with `32*min(8, 2r)` log2-cardinality bits; this is not an F2 vector subspace.
- `C_r` has exactly one fixed point `H* = P_r^{-1}(0)` for every r, including 64.
  A unique fixed point does not imply injectivity.
- Work ladder: 2^16 (r=1), 2^32 (r=2), 2^48 (r=3, not attempted), 2^128 (r>=4).
  These are generic birthday heuristics, not demonstrated attack costs.

Record: `02_CRYPTOGRAPHY/SHA256d/CL007_MULTIRC_STRUCTURAL_THEOREMS_R1.md`.
Probe: `04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py` (standard library only).
Tests: `05_VALIDATION/test_cl007_multirc_probe.py` (unittest, executed by the existing
discovery step; no workflow change required).

**Explicit elimination cascade R1:** `04_IMPLEMENTATIONS/Python/cl007_elimination.py` exposes `reconstruct()`, `residual()` and `verify_candidate()` for r=1,2,3. The reduced map G_r has r 32-bit coordinates; the other 8-r output coordinates are satisfied by the elimination equations. `05_VALIDATION/test_cl007_elimination_verification.py` keeps 200 random states per depth for quick regression; the CI now additionally runs `cl007_elimination.py --samples 10000 --seed 20261210`, meaning 10,000 audit iterations at each r=1,2,3. See `05_VALIDATION/CL007_ELIMINATION_10K_STRESS_PROTOCOL_R1.md`.

**Interpretation boundary:** reconstruction from a known preimage and its original free words is not collision discovery. A collision for fixed C requires two distinct free tuples that are both zeros of G_r. No r=3 collision is claimed; CL-031 and CL-007 remain open. See `02_CRYPTOGRAPHY/SHA256d/CL007_MULTIRC_ELIMINATION_CASCADE_R1.md`.

No non-injectivity is proven for r >= 3. CL-007 (64 rounds) remains OPEN_NOT_PROVEN.
The r=4 barrier excludes this elimination method only, not differential, MITM or SAT
approaches. No reproducible throughput artifact supports a fixed wall-clock estimate for
the r=3 residual search; no such time estimate is asserted.

**Proven (DERIVATION, tests executed):**
- One round is bijective for fixed (W, K); a fixed 64-round schedule is a composition of
  bijections. Explicit inverse implemented and tested both directions.
- **Unique compression fixed point:** because the working-state map P_M is bijective, the
  unique preimage of the zero state gives the unique H* with C_M(H*) = H*. Reproducible
  vectors for the all-zero and all-ones blocks are archived; an independent standard-library
  implementation reproduced both vectors, P_M(H*) = 0 and C_M(H*) = H*.

**Disproven (verified counterexamples, EXECUTED_TEST):**
- **One-round compression is NOT injective** for fixed (W, K). Counterexample constructed
  with the real SHA-256 K0 and the "abc" block W0. Collision differences are confined to
  `(d, -d, d, -d, e, -e, e, -e)`.
- **Two-round compression is NOT injective** for fixed (W_i, K_i). Counterexample found by
  parallel distinguished-point rho (65536 lanes, DP 2^-14) at 3.733e9 evaluations, verified
  by a second, independent plain-Python implementation. Differences obey
  `dc = -da, dd = -db, dg = -de, dh = -df`.

**Method:** an elimination cascade reduces the preimage search to a small residual map —
32 bits at one round, 64 bits at two rounds, 96 bits at three rounds. At four rounds the
cascade breaks: coefficient-2 terms appear in C5 and C8 (verified), so no explicit
elimination exists there.

**Binding limits:**
- These are **free-start** statements about the compression map with arbitrary chaining
  values. They are **NOT** SHA-256 collisions, **NOT** preimages, and **NOT** a security break.
- A unique fixed point does not imply injectivity; the two results are consistent.
- **CL-007 (64-round compression bijectivity in the chaining state) remains OPEN_NOT_PROVEN.**
- CL-022 and CL-024 are registered in 10_RESEARCH_NEGATIVES/ as bounded NR-01 counterexamples; original run metadata is partially NOT_RECORDED and independent review remains pending. See 11_EVIDENCE_GRAPH/.
- CL-015 (arbitrary SHA-256d preimage recovery) remains OPEN.
- The generic r=3 residual search retains a 2^48 birthday heuristic. The later bounded r=3 T3 differential query returned UNKNOWN/timeout; no r=3 collision is claimed. No reproducible wall-clock estimate for an exhaustive residual search is asserted.
- Independent mathematical review of all proofs is still pending.

Primary files:
- `02_CRYPTOGRAPHY/SHA256d/ROUND_INVERSION_PROOF.md`
- `02_CRYPTOGRAPHY/SHA256d/ISR01_CLAIM_REGISTER.csv` (CL-001..CL-039, including the new elimination and subgroup claims)
- `04_IMPLEMENTATIONS/Python/cl007_one_round_probe.py`
- `04_IMPLEMENTATIONS/Python/cl007_two_round_probe.py`
- `05_VALIDATION/CL007_ONE_ROUND_EXECUTION_REPORT_R1.md`
- `05_VALIDATION/CL007_FIXED_POINT_VECTORS_R1.json`
- `05_VALIDATION/test_cl007_fixed_point.py`
- `02_CRYPTOGRAPHY/SHA256d/CL007_MULTIRC_ELIMINATION_CASCADE_R1.md`
- `05_VALIDATION/CL007_ELIMINATION_EXECUTION_REPORT_R1.md` (Actions #49042104414: 113/113 unittest PASS; 12 elimination tests PASS; four explicit pytest groups PASS; 192-record ISR01 artifact uploaded).
- **Post-merge verification:** master Python [#49042439485](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49042439485) and CPU [#49042439386](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49042439386) both SUCCESS on `2dd4e2d1e48432319f76b8a34139cc4b305d5bfe`; 113/113 unittest PASS; 192-record ISR01 artifact #16646200830 uploaded.
- `04_IMPLEMENTATIONS/Python/cl007_elimination.py`
- `05_VALIDATION/test_cl007_elimination_verification.py`
- `08_AGENTS/REVIEWS/CL007_MULTIRC_PRELIMINARY_REVIEW_R1.md` (preliminary only; not independent certification)

### 3.3 General reconstruction and identifiability — EXHAUSTIVE REFERENCE + Z3 TOY ADAPTER + CL-007 BIT-VECTOR FORWARD MODEL IMPLEMENTED; COLLISION SEARCH OPEN

`04_IMPLEMENTATIONS/Python/finite_fiber.py` is the exact exhaustive oracle for explicit finite domains. `04_IMPLEMENTATIONS/Python/finite_fiber_z3.py` adds Z3 model enumeration for finite integer toy models; PR #100 and master CI passed 138/138 tests, with complete fibers matching the exhaustive oracle. Separately, `04_IMPLEMENTATIONS/Python/cl007_bitvector.py` is an exact 32-bit Z3 BitVec forward model for fixed-W/K free-start SHA-256 compression. PR #102 and master Python CI passed 147/147 tests; the demo verified Python/BitVec forward equality at r=1,2,3 and 64 and rechecked the archived r=1/r=2 pairs with their known alternate states pinned. This is not an unconstrained collision search. The earlier PR #99 missing-dependency run #49048724111 remains `TECHNICAL_FAILURE`, not scientific evidence. No r=3 collision or 64-round injectivity result is claimed; CL-031 and full CL-007 remain open.

### 3.4 SHAKE256 / TupleHash256

Keccak-f[1600], SHAKE256 and fixed-output TupleHash256 reference implementation; NIST
SP 800-185 Sample #4 reproduced; tuple-boundary, empty-element and 135/136/137-byte cases
tested; independent PyCryptodome 4.7.0 cross-check agrees; bool-as-int edge case fixed.

Still open: full round-constant and Theta/Rho/Pi/Chi/Iota audit, padding/suffix/XOF review
(#4). The reference is not constant-time and not production-ready.

**Retained security comparison:** a 1024-bit TupleHash256 output has a 256-bit generic
security ceiling, not 512-bit. Output width and security strength must stay distinct.

### 3.4 GI mathematical work

- Exact I-branch reduction `I_(t+1) = q I_t + eps2 g_t` with `q = 1 + eps2 beta`; exact
  finite-sum solution; boundary cases tested.
- Conditional 4x4 coupled closure with `rho(A) > 1` under stated non-negativity assumptions.
- **NORMALIZED_VARIANT_R1** (Kapitány-approved 2026-12-08): K0/T0 reference scales,
  T0 = 1 month, discrete forward-Euler Luck accumulator with L(0) = 0 and simultaneous
  updates, dimensionless gains on Luck/T0, H_stability in [0,1], K > 0 admissibility guard.
  Probe and 14 regression tests. The conditional instability is **inherited, not resolved**.
- Enneagram metaphors are confined to `docs/PHILOSOPHY.md`; no personality label appears in
  any formal equation.

Still open: complete `gamma(t)` law, operational H9 mapping, GI ratio linkage, stabilization
(R2), empirical calibration, independent review (#5). The original transcription in
`research/GI/ORIGINAL_MODEL.md` remains untouched SOURCE_FACT.

### 3.5 Scalar–tensor / extended field theory

The homogeneous scalar equation was re-derived from the written action under a declared
(-+++) convention with a reference scale M_*, giving
`F_ddot = -u'(F) + kappa*rho*F - eta`, with `kappa = xi*Mpl^2/M_*^2` explicitly separated
from the action's xi. The R1 implementation had the opposite sign, producing a finite-time
runaway (blow-up time 3.6181 by quadrature). The corrected sign is implemented with
velocity-Verlet; 47 tests pass; the R1 behaviour stays reproducible under
`convention="legacy_r1"` so the Issue #67 evidence is preserved, not deleted.

Still open: metric field equation with the f(F) factor, Lambda, the Noether/Bianchi
identity, a genuine Landau noise law, and any spatial extension. Former Issue #75 was
confirmed deleted by GitHub (HTTP 410); these research questions remain open but currently
lack a live tracking issue. The probe is a 0+1-dimensional ODE analogy, not a GR solver.

### 3.6 CPU timing-jitter and clock research

RDTSCP C++ probe, CSV structural validator, metadata sidecar with strict consistency checks,
descriptive JSON analyzer with 12 regression tests, Linux/GCC and Windows/MSVC smoke
workflows. Execution-time jitter, DVFS telemetry and direct oscillator phase noise are kept
strictly separate.

Still open: no measurement on the Kapitány's own hardware; no min-entropy estimate; no
SP 800-90B assessment, health tests, conditioner or DRBG.

### 3.7 AI parameters, AI-generated parameters, WidePipe

- Model-weight fingerprinting: pipeline and canonicalization requirements documented; no
  parser, no frozen schema, no real checkpoint fingerprint, no signed provenance.
- AI-generated public parameters: direction and review criteria only; no candidate set.
- GI-WIDEPIPE-1024 / GI-ULTRAPIPE: conceptual targets; no construction, proof or review.
  State width alone does not establish security.



### 3.8 Research negative-results archive

The archive at 10_RESEARCH_NEGATIVES/ separates scientific counterexamples, stability failures and empirical null results from technical failures such as implementation defects, missing data or failed reproduction. The canonical CSV retains seven INCONCLUSIVE solver-query records (including the preregistered five-minute full 64-round timeout test) and two bounded NR-01 SCIENTIFIC_RESULT counterexamples (CL-022 one-round; CL-024 two-round), both REVIEW_PENDING for independent mathematical review. The post-PR #120 master rerun #49142546438 repeated the four fixed-target UNKNOWN controls, the r=3 T3 UNKNOWN query and the full fixed-schedule 64-round UNKNOWN query; the repeated run is documented in the command log and CL-007 execution report without overwriting the original run records. The four controls were not separately preregistered and remain an explicit historical exploratory-process gap. For CL-022/024, original discovery-run IDs and raw campaign artifact SHA-256 values are NOT_RECORDED; later CI runs are witness-regression evidence only, not substitutes for original campaign runs. Their bounded scope excludes full 64-round SHA-256 compression, SHA-256/SHA-256d digest collisions, preimages and general security breaks. EXAMPLE_GI-NR-001_NOT_EXECUTED.md remains illustrative and is not a recorded GI experiment.

---

## 4. CI and recent merges

Active workflows: Python research test suite, CPU timing probe smoke, SHA-02 Bitcoin Core
reference, SHA-02 full CBlockHeader integration, SHA-02 Core midstate, TupleHash independent
cross-check.

The Python suite runs unittest discovery over `05_VALIDATION`, a deterministic 10,000-iteration-per-depth CL-007 elimination stress audit (r=1,2,3), and explicit pytest invocations for the pytest-style modules (scalar-tensor, GI dimensional probe, CL-007 one-round and two-round probes). Unittest discovery imports but does not execute free pytest functions, so each such module needs its own explicit step.

Recent merges:
- **#84–#89** — CL-007 T1–T5 structural analysis, fixed-point theorem, r=1/r=2 counterexamples, standard-library probe, 19 regression tests, claim-register entries and README synchronization.
- **#90** — explicit CL-007 r=1,2,3 elimination reconstruction/residual maps, full-output tests, claim-register extension and research negative-results archive.
- **#91** — post-PR #90 project-state and validation-document synchronization.
- **#92** — 10,000-iteration-per-depth CL-007 stress audit added to Python CI; CL-040 evidence and protocol archived.
- **#93** — synchronize README, validation index, project state and execution report after PR #92.
- **#94** — add the general reconstruction/identifiability analyzer specification as a PROPOSED, NOT IMPLEMENTED research direction.
- **#95** — synchronize README, project state, command log and roadmap after PR #94; record the current master CI results.
- **#73** (`6bbdfe6`) — scalar-tensor sign convention derived from the action; 10 checks passed.
- **#76** (`53b91a8`) — two-round compression non-injectivity counterexample.
- `23062c3` — counterexample constant corrected to `0x0AAF395C`; master suite #589 SUCCESS.

## 5. Independent review queue

Issue states: Issue #7 was rechecked 2026-12-13 and remains OPEN / UNASSIGNED; the general identifiability proposal is linked there for review. Other issue states below require separate current verification:

| Issue | Target | Status |
|---|---|---|
| #4 | Keccak-f[1600], SHAKE256, TupleHash256 | OPEN, unassigned |
| #5 | Original GI recurrence, dimensions, conditional stability | OPEN, unassigned |
| #7 | Bitcoin Core v27.0 SHA-256d and PoW path | OPEN, unassigned |
| #67 | Scalar-tensor sign convention (probe fixed in #73) | CLOSED; 0+1 probe blocker fixed, broader field theory remains open |
| #75 | EFT residuals: metric variation, Lambda, Noether, noise law, SPDE | DELETED (GitHub API 410); research questions still open, no live issue |

A reviewer profile file is not evidence that a review has occurred. No independent
verification is claimed until a review report is merged.

## 6. Governance and phase locks

Reserved to the Kapitány: opening or closing a research phase; authorizing SHA-03;
authorizing ARAKR training; authorizing new agents; accepting a final architecture.

**SHA-03: LOCKED. ARAKR training: LOCKED. Final architecture acceptance: NOT GRANTED.**

No document, branch, CI result or test may imply a lock has been lifted without an explicit,
dated Kapitány decision recorded in `00_COMMAND/COMMAND_LOG.md`.

## 7. Evidence labels

SOURCE_FACT · DERIVATION · EXECUTED_TEST · INDEPENDENTLY_VERIFIED · HYPOTHESIS ·
PROPOSED_ARCHITECTURE · OPEN_QUESTION

Never report a test, commit, upload, measurement or independent verification as completed
unless its evidence is archived.

## 8. Experiment record requirements

Each experiment records: ID and timestamp; source version/commit; runtime, compiler,
hardware; parameters and exact input; expected vs actual result; deviations; evidence class;
independent verification status; archive location and reproduction instructions.

## 9. Cryptographic design baseline

- SHA-256d output is 256 bits; generic birthday collision work is about 2^128.
- A 1024-bit SHAKE256 or TupleHash256 output still has a 256-bit generic security ceiling.
- TupleHash protects tuple boundaries; it does not define the canonical ARAKR state schema.
- A digest alone does not authenticate a publisher; signed provenance is separate.
- No custom construction may be called secure without a complete specification, threat
  model, cryptanalysis, implementation review and independent expert review.
- Reduced-round structural results about the compression map are not attacks on SHA-256.

## 10. Working principles

Prefer falsifiable claims, reproducible experiments, explicit uncertainty and independent
validation. Preserve original definitions and reference values. Record revisions as new
versions rather than silently overwriting the baseline. Never weaken, skip or clip a test to
obtain a green run; preserve disproof evidence alongside the correction.

**This README is a live research-status snapshot, not a claim that the ARAKR architecture is
complete or production-ready.**



The negative-results policy and canonical, populated register are in `10_RESEARCH_NEGATIVES/`; the GI-NR-001 file is an explicitly unexecuted illustration, not research evidence.


**CL-007 sample-size design:** the 200-case unittest set remains the quick regression layer. CI additionally runs 10,000 iterations independently at each r=1,2,3. Branch run [#49043850408](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49043850408), PR run [#49044005750](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49044005750), and post-merge master run [#49044085971](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49044085971) all report 10,000/10,000 reconstructions, 10,000/10,000 eliminated-tail checks and 20,000/20,000 residual checks at every depth. The post-merge master is `40c30a901a177448a9b78e2db9503090055baa8c`; CPU run [#49044086054](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49044086054) also passed. Post-merge ISR01 artifact #16645379392 is archived. Full details: `05_VALIDATION/CL007_ELIMINATION_10K_STRESS_PROTOCOL_R1.md`. This is finite implementation stress testing, not a universal proof or collision search.



**Historical master runtime verification after PR #115 (superseded by PR #118):** Python [#49061454241](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241) and CPU [#49061453961](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061453961) both SUCCESS on the source-bearing code baseline `fba7bb38c50394d6760ba5377a8fc0558107deca` (the run was triggered on docs HEAD `3fd59f6940c1ee1a4be47fd7a9f9963e883e8a9a`; PR #116 later added documentation only). Python: 164 unittest tests; BitVec audit, 10k-per-depth r=1/r=2/r=3 elimination stress and pytest groups 47/14/12/6 PASS. The r=3 T3 query returned UNKNOWN/timeout at 60,012.554 ms. The full unrestricted 64-round fixed-abc two-state query returned UNKNOWN/timeout at 64,371.706 ms with `complete_domain_query=true`; no collision witness or injectivity proof. The 64r formula SHA-256 is `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.


## CL-007 differential and bidirectional research — PR #104 engine merged; PR #109 T3 convention aligned

Research specification: `09_RESEARCH_PROPOSALS/CL007_DIFFERENTIAL_BIDIRECTIONAL_SEARCH_R1.md`.

- Exact additive difference identity: (P_r(H+\Delta)-P_r(H)=-\Delta) is equivalent to a collision of (C_r(H)=H+P_r(H)).
- T3-constrained Z3 BitVec model and one-bit Boolean derivative diagnostic: `04_IMPLEMENTATIONS/Python/cl007_differential.py`.
- Exact bidirectional midpoint model: `04_IMPLEMENTATIONS/Python/cl007_bidirectional.py`.
- Experiment runner: `04_IMPLEMENTATIONS/Python/cl007_differential_demo.py`; exact SMT-LIB formulas, JSON query results and schedule manifest are uploaded as a GitHub Actions artifact.
- Results: `05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`; test protocol: `05_VALIDATION/CL007_DIFFERENTIAL_BIDIRECTIONAL_R1.md`.

**Executed:** the unpinned global T3 differential query found a free-start compression collision at r=1 (30.428 ms) and r=2 (4,084.922 ms) for the fixed padded-`abc` W/K schedule. The r=1 and r=2 witness pairs passed the independent `sha256_round_inverse.py` round implementation and the `cl007_bitvector.py` Z3 BitVec forward model; the post-merge master run also found a second distinct r=2 pair. Canonical Python Actions run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237) passed 159 tests and contains the exact six-formula archive [#16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326).

**Controls:** direct fixed-target and bidirectional midpoint queries returned UNKNOWN/timeouts at 10 s; this is not UNSAT. The midpoint identity is exact, but no meet-in-the-middle speedup is claimed. At the time of this PR #104 validation, no r=3 search or 64-round injectivity query had run; PR #114 subsequently attempted the r=3 T3 differential query and the full-domain fixed-schedule 64-round query, both of which returned UNKNOWN/timeouts. These are reduced-round free-start compression collisions, not SHA-256 message/digest collisions. Independent mathematical review remains pending.

Historical post-PR #109 master verification (superseded by PR #114): Python Actions [#49056297347](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347) and CPU [#49056297379](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297379) both SUCCESS on `841a6e8cda7b53cd9124cbfa03a4710252d2c49a`. Python: 159 tests, BitVec audit, 10k r=1/r=2/r=3 elimination stress and all targeted pytest groups PASS. The run reproduced the already archived canonical r=1/r=2 witnesses (27.141 ms / 3,835.708 ms); it did not produce a third distinct r=2 pair. The distinct second r=2 pair from master run #49054641895 remains separately archived. Independent Python-round and Z3 BitVec forward checks PASS. Direct fixed-target and bidirectional midpoint controls remain UNKNOWN at 10 s, not UNSAT. CL-007 artifact [#16651881906](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347/artifacts/16651881906): 13 entries, ZIP SHA-256 `8329ccf530d4ae7b01bc6e9a62d20b284e8af0a5afd3d4dfe965e1c8ddb41932`; six formula hashes match JSON metadata. ISR01 artifact [#16651279198](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49056297347/artifacts/16651279198): 192 records; ZIP SHA-256 `f9d30d7415c1249082b8a0ec5e7f15b928f3034f833b9c2773cee9bd042bab8e`; all nine internal file hashes match. Full vectors and integrity records: `05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`.

Bitcoin terminology correction: `02_CRYPTOGRAPHY/BITCOIN_ECDLP_AND_POINCARE_DISTINCTION_R1.md` separates address decoding, hash-preimage questions, secp256k1 ECDLP and the Poincare theorem. A balanced baby-step/giant-step search retains the generic 2^128 work scale with 2^128 stored points; Pollard rho retains the same expected group-operation scale with low memory. Two workers do not reduce the exponent.


## CL-007 64-round fixed-schedule global two-state query — PR #114

- PR [#114](https://github.com/NagyLP/ARAKR-RESEARCH/pull/114) merged at `fba7bb38c50394d6760ba5377a8fc0558107deca`; it adds the global two-state BitVec model, paired 64-round runner, regression tests, preregistration and CI archive step.
- Master Python run [#49060351343](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343) completed successfully; 164 unittest tests passed. The full 512-bit, no-T3-restriction fixed padded-abc query returned **UNKNOWN / timeout** at the 60,000 ms limit (reported elapsed 65,063.122 ms; Z3 5.5.0; `complete_domain_query=true`).
- Query artifact [#16653129787](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129787): 111,688-byte ZIP; SHA-256 `26d8774024587b30e0cd79243b96afa919b5c0c0bcc30382a88158a9a1920a16`. The downloaded ZIP digest was recomputed and matched GitHub. The archived SMT-LIB formula is 719,331 bytes; its SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` matches the JSON and manifest.
- The same run's r=3 T3 differential query returned UNKNOWN/timeout at 60 seconds; no r=3 collision witness was produced. Its seven-formula archive is [#16653129589](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351343/artifacts/16653129589).
- CPU build/smoke run [#49060351320](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49060351320) succeeded on Linux/GCC and Windows/MSVC.
- **Interpretation:** CI PASS means the tests/runner/archive steps completed, not that injectivity was proved. UNKNOWN is inconclusive. The fixed-schedule result does not generalize to all schedules, and CL-007 remains OPEN_NOT_PROVEN. Independent mathematical review remains pending.
- Full execution record: [CL007_64R_GLOBAL_QUERY_EXECUTION_REPORT_R1.md](05_VALIDATION/CL007_64R_GLOBAL_QUERY_EXECUTION_REPORT_R1.md).
- Consolidated r=3/64-round result matrix and artifact evidence: [CL007_64R_GLOBAL_QUERY_RESULTS_R1.md](05_VALIDATION/CL007_64R_GLOBAL_QUERY_RESULTS_R1.md).


**Historical post-PR #115 master artefacts (superseded by PR #118):** differential [#16654266142](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241/artifacts/16654266142) ZIP SHA-256 `991ad7e3410b578f45f035d5d0d67268e79e8c60763d2ae0db89ff9a73532196`; global 64r [#16653882382](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241/artifacts/16653882382) ZIP SHA-256 `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`; ISR01 [#16653408637](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49061454241/artifacts/16653408637) ZIP SHA-256 `f6f6c49183694b9a64e322a4bd6fbb96c96acaec13dfdfb812bbfee5fff9a657`. All downloaded ZIP digests matched GitHub; ISR01 has 8/8 manifest-listed files checked and 192 trace records.


## 8. Historical master evidence snapshot after PR #118 (superseded by PR #119)

The documentation baseline audited for this synchronization is master commit
`d75391906a11ea7a607f6fb690bbd10a53ca7436`. GitHub reports PR #115 contained
8 commits; the default-branch history at this snapshot contains 638 commits.

- PR #115 merged at `3fd59f6940c1ee1a4be47fd7a9f9963e883e8a9a`.
- PR #116 merged at `ce0a7f789d7ae6e3d106902fe176abbdaeb28634`.
- PR #117 closed without merge; its branch was not merged as a unit.
- PR #118 merged at `d75391906a11ea7a607f6fb690bbd10a53ca7436`, documentation-only.
- The last source-bearing revision remains PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`.

**Post-PR #118 master CI:** Python run [#49063317620](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317620)
and CPU run [#49063317588](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317588)
both completed SUCCESS. Python: 164 unittest tests; pytest groups 47/14/12/6 PASS;
the r=1/r=2/r=3 elimination audit passed 10,000 cases per depth.

**Latest CL-007 outcomes:** r=1 and r=2 free-start differential searches found collision
witnesses, independently checked by the Python round implementation and Z3 BitVec
forward model. The r=3 T3-constrained query returned UNKNOWN/timeout after 60,013.015 ms.
The complete unrestricted 64-round two-state query returned UNKNOWN/timeout after
64,861.136 ms, with `complete_domain_query=true` and formula SHA-256
`c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
Neither UNKNOWN result is UNSAT or a proof of injectivity.

GitHub artifact API digests are recorded in `00_COMMAND/COMMAND_LOG.md` and the
CL-007 validation reports. They are not represented here as newly rehashed local files.
The finite-state toy adapter's `GLOBAL INJECTIVITY: NONINJECTIVE` line is not the
CL-007 64-round SHA-256 result.

The scalar–tensor blocker reported earlier was corrected through PR #73; Issue #67 is
closed. The revised 0+1-dimensional homogeneous ODE, 47 passing scalar–tensor tests and
preserved `legacy_r1` path are distinct from a full spatial field-equation validation.

**Open boundaries remain:** CL-007 is OPEN_NOT_PROVEN; independent external review of
the mathematical derivations and solver encoding remains pending. SHA-03 and ARAKR
training remain LOCKED.


## 9. Historical master evidence snapshot after PR #119 — discipline audit (superseded by PR #120)

- Audited master HEAD: c376b6f327420306e6da6c3c1db6851db32f7eeb; repository default-branch history: **641 commits** (6 pages × 100 plus 41).
- PR #119 is merged; it changed documentation only. The merge commit has two parents (d753919... and 9abb8f8...), so the observed commit graph is a merge commit, not a squash commit.
- PR #116 also integrated PR #115 into its branch through merge commit 62257f6...; PR #117 was closed without merge after divergence. This is the branch-stacking pattern the new discipline gate is designed to reject.
- Latest Python Actions #49064724649 and CPU Actions #49064724577 both SUCCESS. Python: 164 unittest tests, BitVec audit, 10,000 samples at each elimination depth, pytest groups 47/14/12/6. Linux/GCC and Windows/MSVC smoke jobs PASS.
- Latest CL-007: r=1/r=2 fixed-schedule free-start reduced-round collision witnesses were independently forward-checked by the second Python round implementation and the Z3 BitVec model. r=3 remains UNKNOWN/timeout (60,012.813 ms); full 64r remains UNKNOWN/timeout (65,060.890 ms). Neither is SAT/UNSAT evidence.
- The 64r SMT-LIB formula remains 719,331 bytes with raw SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa. The current ZIP artifact #16655771059 was downloaded and locally rehashed; SHA-256 74db479dda04124212719998981e28b2ebc836dc62ca7515c2fc1cbb585e8953 matched GitHub. Differential ZIP #16655631479 likewise matched local SHA-256 495547cf2ec5ae5ee2686988edd2ba3a2a68e75cf8c9bc5c781be213e34f5f3b.
- **New reproducibility finding:** the r=3 raw SMT-LIB hash changed from 17857cadaeb3d7001501e8d2dfeba7477dd1f99faa5e683918a9df03d1e0ce80 to 31380ddf12616260bf13f44376aa1f66e24738ef4ea5901accfb392b55735456 although the source implementation is unchanged. The r=2 direct and bidirectional control formula hashes also changed. Replacing each distinct Z3 temporary ?xNNN binder with a deterministic unique name yielded byte-identical normalized text for every changed formula. This points to serializer alpha-renaming, not a discovered mathematical difference; canonical hashing is not yet implemented. Historical raw hashes remain untouched.
- The previous Issue #75 link is invalid: GitHub API returns HTTP 410, “This issue was deleted”. The associated EFT questions remain open, not solved.
- Active ruleset Elsőtiszt currently restricts default-branch creation/deletion only; it does not require PRs or checks. Owner and GitHub App are listed as always bypass actors. The new workflow is a check, not yet a technically mandatory host gate. Repository administration must require the check and PRs and remove routine unrestricted bypass.
- SHA-03 and ARAKR training remain LOCKED; no phase or final architecture acceptance is changed.


## 10. Master evidence snapshot after PR #120 — post-merge verification

- **Current master HEAD:** `f52f8aaaadf347accbe53578a5ba5ebe491761db`; PR [#120](https://github.com/NagyLP/ARAKR-RESEARCH/pull/120) merged. PR #120 changed governance, documentation, validation and CI; the last source-bearing CL-007 implementation remains PR #114 `fba7bb38c50394d6760ba5377a8fc0558107deca`.
- **Post-merge CI:** Python [#49142546438](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546438) and CPU [#49142546419](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49142546419) both SUCCESS. Python ran 174 unittest tests; BitVec forward-equivalence checks r=1,2,3,64 passed; elimination stress and pytest groups 47/14/12/6 passed. Linux and Windows/MSVC smoke jobs passed.
- **CL-007:** r=1/r=2 fixed-schedule free-start reduced-round collision witnesses reproduced and passed the independent Python-round and BitVec forward checks. Four fixed-target controls returned UNKNOWN/timeouts; r=3 T3 query UNKNOWN/timeout at 60,012.367 ms; complete fixed-schedule 64-round two-state query UNKNOWN/timeout at 64,552.081 ms. Neither UNKNOWN is UNSAT. CL-007 remains OPEN_NOT_PROVEN.
- **Artifact integrity:** differential archive #16687618511 ZIP SHA-256 `b0c0df721bb0744594fd6c93ac5b56debe7780b504b44a0720b8ec418759d35c`; global64 archive #16688282042 ZIP SHA-256 `66589c6ed7f76b3e5986f7531cfe283f7ffb85457fa2f2cc7cf6d50c8d5c23b6`; ISR01 archive #16687943217 ZIP SHA-256 `40cfd1204ce36ebe8826acd9f82a39ed71abd27780074b6eacccb4557538a2c5`. All three were downloaded and locally rehashed; each matched the Actions artifact API. The global64 SMT-LIB member also matched its JSON/manifest digest; ISR01 manifest checks passed and contained 192 records.
- **Open research gates:** independent review of T1–T5, the differential model and solver encoding remains pending; the r=3 and full 64-round questions remain inconclusive. The observed formula raw-hash/temporary-binder naming reproducibility issue is still a separate implementation task; this documentation-only PR does not alter it.
- **Governance:** SHA-03 and ARAKR training remain LOCKED; no agents activated; final architecture acceptance NOT GRANTED. Repository administrators still need to make the Research discipline check mandatory in the active GitHub ruleset and review bypass actors.


## 11. Master evidence snapshot after PR #122 — lifecycle governance

- **Current master HEAD:** \`c7a65a60cdbafb72116694f86528eacc3d28a3e9\`; PR [#122](https://github.com/NagyLP/ARAKR-RESEARCH/pull/122) merged.
- The full mandatory research cycle, its process mathematics and invariants, the preregistration template, initial and post-refinement testing rules, central Evidence Graph, CL-022/CL-024 NR-01 archive entries and structural CI validators are now on master. See section 1.1 and \`00_COMMAND/RESEARCH_LIFECYCLE_EVIDENCE_CONTINUITY_R1.md\`.
- **PR #122 checks:** all six workflows SUCCESS: Research discipline #49150532040; Python #49150532072 (187 unittest tests and focused pytest groups 47/14/12/6 PASS); CPU #49150532102; SHA-02 Core reference #49150532100; CBlockHeader #49150532047; TupleHash #49150532084.
- **CL-007:** r=1 and r=2 fixed-schedule/free-start reduced-round witnesses were verified by the separate round implementation and BitVec forward model. The r=3 T3-constrained query remains UNKNOWN/timeout (60,162.066 ms); the full fixed-schedule 64-round two-state query remains UNKNOWN/timeout (65,074.257 ms). No r=3 or 64-round collision/injectivity conclusion is claimed; CL-007 remains OPEN_NOT_PROVEN.
- **Artifacts:** differential #16691980812 (17,358 bytes; GitHub SHA-256 \`db203fe289f3edbc47bbbd17e6fca81c3522c1b5ad88dd5a8b5e007b4c77ec22\`); global64 #16691751910 (111,687 bytes; \`6474297b1685968a6ab5db0be51617cea739fca0b5ba9da1e8b3cfae36aa2184\`); ISR01 #16691746691 (15,752 bytes; \`cf95fdf881faa07ad160f5ec109d4931bf580f7090d048294f756150037b113b\`). The differential archive was downloaded and locally rehashed; the other two digests are recorded from the Actions API/log.
- **Evidence caveats:** CL-022/CL-024 original discovery Run IDs and raw campaign artifact hashes remain NOT_RECORDED; independent mathematical review is pending. Later CI is not a substitute for missing original-run evidence.
- **Governance:** SHA-03 and ARAKR training remain LOCKED; no agents activated; final architecture acceptance NOT GRANTED. Repository ruleset administrator configuration is still needed to make the workflow a mandatory, non-bypassable host-level gate.
- **Post-merge status:** Python #49151336830 and CPU #49151336868 were queued at the time this synchronization was prepared; their completion is not inferred.


## 12. CL-007 complete 64-round query — preregistered five-minute solver repeat

- **Experiment:** ARAKR-CL007-64R-GLOBAL-5MIN-20261213; preregistration 05_VALIDATION/CL007_64R_GLOBAL_QUERY_5MIN_PREREGISTRATION_R1.md; execution report 05_VALIDATION/CL007_64R_GLOBAL_QUERY_5MIN_EXECUTION_REPORT_R1.md.
- **Branch / tested revision:** research/cl007-64r-global-5min-20261213, commit 1ea525d3ffd3a69255bc821737410bd9ebaf7aa8; created from master d803b318eacd10134ba70c096198509c62f7df1e. PR #124 merged this preregistration, execution report, result register entry, Evidence Graph trace and documentation into master at `0151f55c979198f5098db796d43a0dcebf289d7f`.
- **Frozen query:** complete 64-round free-start two-state QF_BV query for one fixed full padded-abc schedule; 512 unrestricted symbolic input bits; no T3 constraint. The model, schedule, constants, solver version and assertions were unchanged from the 60-second baseline; only the Z3 timeout was increased to 300,000 ms.
- **Execution:** Python research workflow [#49152680714](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714) SUCCESS; CPU build/smoke [#49152680707](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680707) SUCCESS. The Python run completed 187 unittest tests, the BitVec model audit, the 10k-per-depth r=1/2/3 elimination audit and focused pytest groups 47/14/12/6.
- **Solver outcome:** UNKNOWN, reason_unknown=timeout, configured timeout_ms=300000, wrapper elapsed 304267.892 ms, complete_domain_query=true, Z3 5.5.0. There is no SAT witness and no UNSAT injectivity proof. UNKNOWN is not UNSAT.
- **Formula identity:** 719,331-byte SMT-LIB; SHA-256 c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa, identical to the 60-second baseline. The solver's longer budget did not resolve the fixed-schedule query.
- **Artifact and integrity:** [#16692358980](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714/artifacts/16692358980), 111,689 bytes, ZIP SHA-256 2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4; locally downloaded and rehashed with a matching GitHub digest. The formula member was also recomputed and matches JSON/manifest.
- **Archive classification:** CL007-64R-GLOBAL-5MIN-20261213 entered in the canonical negative-results register as INCONCLUSIVE_SOLVER_QUERY; linked as separate TEST/RUN/ARTIFACT nodes in 11_EVIDENCE_GRAPH/. CL-007 remains OPEN_NOT_PROVEN. This does not establish injectivity/non-injectivity across all schedules, a SHA-256/SHA-256d digest collision, preimage or practical security break.
- **Next gate:** independent mathematical review remains pending. A further timeout increase is not automatic; any next attempt requires a new preregistration and a justified solver-strategy or encoding change.

## 13. Master snapshot after PR #124 — CL-007 five-minute solver test archived

- **Current master HEAD:** `0151f55c979198f5098db796d43a0dcebf289d7f`; [PR #124](https://github.com/NagyLP/ARAKR-RESEARCH/pull/124) MERGED.
- **PR validation:** all six workflows SUCCESS on the final PR head: Research discipline #49154407953; Python #49154407873; CPU #49154407904; CBlockHeader #49154407887; Bitcoin Core v27 reference #49154407949; TupleHash #49154407866. The PR Python run uses the ordinary 60,000 ms solver setting; it is not the five-minute experiment run.
- **Registered five-minute execution:** Python push run #49152680714 returned UNKNOWN / timeout with timeout_ms=300000, wrapper elapsed 304267.892 ms, complete_domain_query=true, Z3 5.5.0. No SAT witness and no UNSAT proof; CL-007 remains OPEN_NOT_PROVEN.
- **Formula identity:** same 719,331-byte SMT-LIB and SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa` as the one-minute baseline. The longer budget did not change the encoded query.
- **Artifact:** [#16692358980](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49152680714/artifacts/16692358980), 111,689 bytes, ZIP SHA-256 `2e6147ae76182a589d14c53478191d8e7d3a3f4f3399670d951840a1c6e776f4`; downloaded and locally rehashed, matching GitHub. Formula member hash also matches the JSON/manifest.
- **Archive:** canonical negative-results register now has seven INCONCLUSIVE solver-query records and two bounded NR-01 results. The five-minute run is classified as INCONCLUSIVE_SOLVER_QUERY; the Evidence Graph has separate test, run and artifact nodes.
- **Post-merge verification:** master CPU workflow #49154829496 SUCCESS; master Python workflow #49154829423 SUCCESS. A separate push-triggered repeat on the experiment branch (#49154400895) was still running when this note was synchronized; it is not substituted for the primary registered five-minute run #49152680714.
- **Interpretation:** fixed padded-abc schedule only; no universal SHA-256 injectivity result, SHA-256/SHA-256d digest collision, preimage or practical security break. Independent mathematical review remains pending.

## 14. CL-007 unified preimage-fiber and bijectivity architecture — authorized 2026-12-13

Kapitány authorized a coherent CL-007 implementation cycle covering a common solver result contract, fixed-point tracking, differential structure analysis, forward/reverse fixed-target search, r=3 reduced residual-fiber work, continued r=64 global analysis and documentation.

The development branch is based on master `fdb5193cb374c444fd8ca3683c11d1fb7648965e`. Implementations are kept modular:
- `04_IMPLEMENTATIONS/Python/solver_result.py` — target-fiber and global bijectivity classifications, with UNKNOWN kept distinct from ZERO/UNIQUE.
- `04_IMPLEMENTATIONS/Python/cl007_fixed_point_tracker.py` — unique fixed-point construction/verification by round depth and schedule perturbation.
- `04_IMPLEMENTATIONS/Python/cl007_structure_analyzer.py` — exact Boolean finite differences, higher-order bit interactions and sparse influence profiles.
- `04_IMPLEMENTATIONS/Python/cl007_bijectivity_search.py` — shared forward collision, reverse fiber and midpoint search results.
- `04_IMPLEMENTATIONS/Python/cl007_r3_residual_search.py` — 96-bit per-target r=3 residual map query; result scope is one fixed target, not global r=3 injectivity.

The first new r=3 confirmatory query is preregistered against the zero chaining state and the first three words of the canonical padded-abc schedule. Its exact source revision, solver result, formula digest and artifact digest are to be added only after the dedicated GitHub Actions execution returns. No result is assumed at this snapshot.

A project-wide gate has been added: a newly observed pattern cannot narrow a solver domain until it has been recorded and justified as a separate mathematical claim, with necessary/sufficient direction and review limits explicit.

The existing full 64-round unrestricted two-state query is retained unchanged as the global baseline. Its latest five-minute result remains UNKNOWN/timeout. The new tools do not claim a solution or a runtime speedup.

Phase locks remain unchanged: SHA-03 LOCKED; ARAKR training LOCKED; no agents activated; final architecture acceptance not granted. This scoped implementation is not an accepted final architecture.

## 15. CL-007 unified preimage-fiber validation — 2026-12-13

**Implementation branch:** research/cl007-unified-fiber-bijectivity-r1  
**Validated commit:** f7153f0ae4da052b34d7030809af9b278e943f00  
**Python Actions:** #49164341506 SUCCESS — 212 unit tests / 2.106 s; finite-fiber Z3 and BitVec audits passed.  
**CPU Actions:** #49164341610 SUCCESS — Linux/GCC and Windows/MSVC.  

New r1 and r2 T3 differential searches found additional fixed-schedule free-start reduced-round compression collision pairs; both passed separate Python round and BitVec recomputation. Four target-specific direct/midpoint queries (r1/r2) returned UNKNOWN/timeout. The r3 T3 query returned UNKNOWN/timeout at 60 s. The unrestricted 512-bit r64 query returned UNKNOWN/timeout at 64,280.412 ms with the same formula hash as the earlier baseline. These scopes and results are entered in the canonical negative-results register and evidence graph; CL-007 full 64-round injectivity remains OPEN_NOT_PROVEN.

Three Actions archives were downloaded and rehashed locally: differential #16696799792 (sha256:b5ef86849cffd40523cf57de0cebd42b986ef2b424fdb6c25f0bb0cdbc47af83), r64 #16697765383 (sha256:e3588fbed92b22f704525489176644782354a722a7ac72308d9c54e90c351c8a), and ISR01 192-record trace #16697087248 (sha256:7e2ff689302e887d74d00c96977e3c4b21dc1fde4de80e07c63ee4961ac2ec07).

The preregistered r3 96-bit fixed-target experiment has not yet executed at this snapshot; the dedicated Actions step was skipped because the run commit lacked its one-time trigger marker. No result is claimed. SHA-03 and ARAKR training remain LOCKED; no agents were activated; final architecture acceptance remains reserved to Kapitány.
