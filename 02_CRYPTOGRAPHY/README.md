# Cryptography Research

## Workstreams and current evidence

### SHA-02 — Bitcoin Core v27.0 / SHA-256d / Proof-of-Work

Pinned Bitcoin Core source: `d82283950f5ff3b2116e705f931c6e89e5fdd0be`.

**Executed:**
- Genesis header serialization, double-SHA256, displayed hash byte order and PoW integer interpretation traced against pinned source.
- Python reference reproduces C1, C2, C3 and the displayed Genesis hash.
- Native C++ integration executes the pinned `CBlockHeader::GetHash()`, `HashWriter`, `CSHA256`, compact target decoding and `CheckProofOfWork()` paths.
- Deterministic 192-round reconstruction archived and cross-checked byte-for-byte with C++.

**Open:** independent source audit [Issue #7](https://github.com/NagyLP/ARAKR-RESEARCH/issues/7) and authentic provenance of the historic R8 record. Pinned Core `CSHA256` internal C1 readback has executed and passed; see `../05_VALIDATION/SHA02_CORE_C1_MIDSTATE_EXECUTION_REPORT_R1.md`. The full Bitcoin Core node is not built.

### SHA-256 fixed-round inversion and ISR01

- The fixed-W/K single-round transformation has an explicit inverse. Composition gives a bijective 64-round working-state transformation for a fixed schedule.
- This does **not** prove complete SHA-256 compression bijectivity in the initial chaining state. The feed-forward second operand depends on that state; CL-007 remains OPEN_NOT_PROVEN.
- Proof: `SHA256d/ROUND_INVERSION_PROOF.md`. Code: `../04_IMPLEMENTATIONS/Python/sha256_round_inverse.py`.
- ISR01-1.0 schema and generator: `SHA256d/TRACE_FORMAT.md` and `../04_IMPLEMENTATIONS/Python/sha02_isr01_trace.py`.
- Claim ledger: `SHA256d/ISR01_CLAIM_REGISTER.csv`.
- The older 192-round CSV/JSONL archive remains a different format and does not establish historic R8 provenance or a direct Core-internal 192-round trace.

### SHAKE256 / Keccak-f[1600]

Normative source: NIST FIPS 202 — https://csrc.nist.gov/pubs/fips/202/final

The Python reference has tested known-answer vectors, including empty input and `abc`, and relevant rate/padding boundaries. Full independent source review of all 24 round constants, permutation steps, absorption, suffix, padding and XOF remains open in [Issue #4](https://github.com/NagyLP/ARAKR-RESEARCH/issues/4). The Python reference is research code, not constant-time or production-ready.

### TupleHash256 / cSHAKE

Normative source: NIST SP 800-185 — https://csrc.nist.gov/pubs/sp/800/185/final

The reference reproduces the recorded NIST TupleHash256 sample and tests tuple boundaries, empty inputs, customization and selected rate boundaries. PyCryptodome 4.7.0 independently agrees for the recorded vectors and cases. Full Keccak-f and encoding audit remains open in Issue #4.

A requested output length of 1024 bits is 128 bytes; it does not imply 512-bit security. TupleHash element boundaries do not replace a canonical application schema.

### CPU timing-jitter research

The RDTSCP probe measures TSC tick deltas around a deterministic memory-access workload. The merged descriptive analyzer reports distribution statistics, lag-1 correlation and AUX diagnostics, and hashes both the CSV and metadata sidecar. PR #56 added strict metadata validation and CSV/sidecar cross-checks; 12 analyzer-specific tests passed in GitHub Actions.

This is not an entropy-source assessment. No ARAKR min-entropy estimate, SP 800-90B evaluation, RNG, conditioner, DRBG or key output exists. TSC ticks are not assumed to be core cycles or direct oscillator/PLL phase noise. See [CPU timing-jitter research](CPU_CLOCK_JITTER_ENTROPY_RESEARCH_R1.md) and [validation status](../05_VALIDATION/README.md).

**Direct oscillator / PLL phase-noise research** is a separate physical-source hypothesis (currently 5% on the project dashboard). The RDTSCP probe is not a phase-noise analyzer, and no calibrated phase-noise measurement is archived. AI-generated public parameters are a separate cryptographic research direction from AI model-weight fingerprinting. Both are tracked in the [ARAKR Research Roadmap R1](../09_RESEARCH_PROPOSALS/ARAKR_RESEARCH_ROADMAP_R1.md).

### GI-WIDEPIPE-1024

Research target only: 2048-bit internal state and 1024-bit output. No complete construction or security proof is currently archived. The internal state width does not, by itself, establish 512-bit collision resistance.

### GI-ULTRAPIPE

Long-term concept only: 4096-bit state and 2048-bit output. Not a specified or implemented construction.

## Security rule

Do not call a custom construction secure without a complete specification, a threat model, cryptanalytic analysis, implementation review and independent expert review.


## SHA-256 normative reference status — 2026-12-07

The SHA-256 implementation and fixed-round proof use **NIST FIPS PUB 180-4**, particularly §§3.2, 4.1.2 and 6.2 ([official publication](https://doi.org/10.6028/NIST.FIPS.180-4)). NIST's current [Hash Functions publications index](https://csrc.nist.gov/Projects/Hash-Functions/publications) lists FIPS 180-4 as **Final** and does not list an issued FIPS 180-5 replacement. NIST's [2023 revision decision](https://csrc.nist.gov/News/2023/decision-to-revise-fips-180-4) announced a planned revision (including removal of SHA-1), but that is not itself a published replacement standard. Do not label FIPS 180-5 as current or final without a newer NIST publication record.


## SHA-256 compression structure — CL-007 multi-round research

- The existing T1–T5 record is in SHA256d/CL007_MULTIRC_STRUCTURAL_THEOREMS_R1.md.
- T3 describes an additive subgroup of (Z/(2^32 Z))^8, not an F2 vector subspace. The quantity 32*min(8,2r) is log2-cardinality in bits, not vector-space dimension.
- The explicit r=1,2,3 elimination cascade and residual maps G_r are in SHA256d/CL007_MULTIRC_ELIMINATION_CASCADE_R1.md and ../04_IMPLEMENTATIONS/Python/cl007_elimination.py.
- Reconstruction from a known preimage and its free words is not collision discovery. For a fixed target C, a collision requires two distinct free tuples with zero residual. No r=3 collision is claimed.
- CL-031 (r>=3 non-injectivity) and CL-007 (full 64-round compression injectivity) remain OPEN / OPEN_NOT_PROVEN respectively.
- Generic birthday estimates are heuristics, not demonstrated attack costs. No elapsed-time estimate is recorded without reproducible throughput evidence.


## CL-007 differential and bidirectional search R1

- Research specification: `../09_RESEARCH_PROPOSALS/CL007_DIFFERENTIAL_BIDIRECTIONAL_SEARCH_R1.md`.
- Exact modular differential identity and T3-constrained solver: `../04_IMPLEMENTATIONS/Python/cl007_differential.py`.
- Symbolic forward/backward midpoint engine: `../04_IMPLEMENTATIONS/Python/cl007_bidirectional.py`.
- Bounded experiment runner: `../04_IMPLEMENTATIONS/Python/cl007_differential_demo.py`; the Python CI workflow runs r=1/r=2 unconstrained T3 differential controls and direct/bidirectional fixed-target controls with a 10 s per-query timeout.
- Validation: `../05_VALIDATION/test_cl007_differential_bidirectional.py` and `../05_VALIDATION/CL007_DIFFERENTIAL_BIDIRECTIONAL_R1.md`.
- Executed result: unpinned T3 differential searches found free-start r=1 and r=2 collision witnesses on the fixed padded-abc schedule. Both passed independent Python round and Z3 BitVec forward checks. Full vectors, formula hashes and controls: `../05_VALIDATION/CL007_DIFFERENTIAL_SEARCH_RESULTS_R1.md`; canonical experiment run [#49054173237](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237); exact formulas/JSON/manifest artifact [#16650448326](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054173237/artifacts/16650448326). Post-merge master run [#49054641895](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895) passed 159 tests and returned a second, distinct r=2 witness, independently verified by both forward implementations; CPU run [#49054641750](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641750) also passed. Master formula archive [#16650694181](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49054641895/artifacts/16650694181). Final post-PR106 master run [#49055583380](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055583380) passed 159 tests and reproduced the canonical r=1/r=2 witnesses (29.976 ms / 4,090.011 ms); CPU run [#49055582962](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055582962) passed. Exact final archive [#16651900289](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49055583380/artifacts/16651900289) has six formulas whose hashes were locally verified. Direct fixed-target and bidirectional controls timed out (UNKNOWN). No r=3 or 64-round result is claimed; independent review remains pending.

## Bitcoin ECDLP and Poincare distinction

See `BITCOIN_ECDLP_AND_POINCARE_DISTINCTION_R1.md`. Address decoding, HASH160/SHA-256 preimage recovery, secp256k1 ECDLP and the Poincare theorem are separate problems. Generic classical ECDLP work on a 256-bit prime-order group is about 2^128 elliptic-curve group operations; this is not a measured runtime. A balanced baby-step/giant-step split retains the same generic 2^128 work scale with about 2^128 stored points; Pollard rho has the same expected group-operation scale with much lower memory. Two AI workers do not reduce that exponent. See Section 6 of the Bitcoin/ECDLP reference.


## PR #115 post-merge master runtime reproduction

Master Python #49061454241 and CPU #49061453961 both SUCCESS. The r=3 T3 query returned UNKNOWN/timeout 60,012.554 ms. The full unrestricted 64-round fixed padded-abc two-state query returned UNKNOWN/timeout 64,371.706 ms with `complete_domain_query=true` and formula SHA-256 `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`. Master full64 artifact #16653882382 ZIP SHA-256 `82a1074531c6f0a3c1c66c20861d45ee672a8bea46e5b8ff1c7ef9f498e8468c`. Both queries remain INCONCLUSIVE; fixed-schedule injectivity is OPEN_NOT_PROVEN.


## PR #118 post-merge master rerun — CL-007 current execution

The current documentation audit base is master `d75391906a11ea7a607f6fb690bbd10a53ca7436`;
the last source-bearing implementation revision remains PR #114
`fba7bb38c50394d6760ba5377a8fc0558107deca`.

- Python Actions [#49063317620](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317620) SUCCESS (164 unittest tests; pytest groups 47/14/12/6; CL-007 elimination audit 10,000 samples at each of r=1,2,3).
- CPU Actions [#49063317588](https://github.com/NagyLP/ARAKR-RESEARCH/actions/runs/49063317588) SUCCESS (Linux/GCC and Windows/MSVC).
- Free-start differential searches: r=1 collision witness at 40.818 ms, formula SHA `dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66`; r=2 collision witness at 5,933.570 ms, formula SHA `bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea`. Both passed the independent Python round implementation and Z3 BitVec forward model.
- r=3 T3 query: UNKNOWN/timeout at 60,013.015 ms; no witness and no UNSAT.
- Full unrestricted 64-round two-state query: UNKNOWN/timeout at 64,861.136 ms; `complete_domain_query=true`; formula SHA `c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa`.
- Direct and bidirectional fixed-target controls at r=1/r=2 returned UNKNOWN at their ~10 s limits. UNKNOWN is not UNSAT.
- Current master artifacts: differential #16655295495, global 64r #16655335732, ISR01 #16654289516. Their GitHub artifact API digests are recorded in the command log; no local rehash is claimed here.

The separate finite-state toy adapter's `GLOBAL INJECTIVITY: NONINJECTIVE` line is not a result for the SHA-256 64-round query. CL-007 remains OPEN_NOT_PROVEN; no all-schedules theorem, full SHA-256 message/digest collision, SHA-256d collision or Bitcoin result follows.

## CL-007 fixed-target r=3 reduced-residual query R1

A new fixed-target query is preregistered in ../05_VALIDATION/CL007_R3_FIXED_TARGET_RESIDUAL_PREREGISTRATION_R1.md. It fixes one padded-abc schedule and one target C0 generated from a known state H0, then searches for a second free tuple (e,f,g) whose exact r=3 residual is zero. The elimination identities satisfy five of eight output coordinates by construction, leaving three 32-bit residual equations and exactly 96 symbolic bits. This is a fixed-target alternate-preimage query; it is not the earlier 448-bit free-state/T3 two-state differential query. Its UNSAT result, if obtained, would be specific to the one target and schedule. The executed 60-second query returned UNKNOWN/timeout (run #49190652514); formula SHA-256 e14c0bace95fbee2b2c1f5e476f0199f163da8d40abd1be3e99f456d9438a67d. No alternate preimage or target-specific uniqueness proof was produced. Implementation: ../04_IMPLEMENTATIONS/Python/cl007_reduced_residual_solver.py; execution report: ../05_VALIDATION/CL007_R3_FIXED_TARGET_RESIDUAL_EXECUTION_REPORT_R1.md.

## CL-007 2-adic linear elimination R1

The exact scalar congruence routine over Z/(2^n Z) is in ../04_IMPLEMENTATIONS/Python/two_adic_linear.py. It solves isolated equations ax=b exactly, reports valuation and branch multiplicity, and includes a helper for kernel cardinality of an already supplied Smith-diagonal system. It does not compute a general Smith normal form and it does not approximate the nonlinear SHA-256 round function. Naive modulo-2^k lifting across SHA-256 rotations is explicitly disallowed without a separate proof. No solver pruning is authorized by an empirical pattern alone. Specification: SHA256d/CL007_2ADIC_ELIMINATION_R1.md; tests: ../05_VALIDATION/test_two_adic_linear.py.

## SHA-256d hierarchical graph model R1

A first typed directed-acyclic graph representation is specified in SHA256d/SHA256D_GRAPH_MODEL_R1.md and implemented in ../04_IMPLEMENTATIONS/Python/sha256d_graph_model.py. The model exposes the inner and outer SHA-256 padding, per-block 64-word schedules, 64 round transitions, feed-forward boundaries and digest serialization. Its local Boolean factor catalogue defines XOR, AND, NOT, Ch, Maj and full-adder indicator relations. The Bitcoin Genesis 80-byte header is the fixed conformance instance: two inner compression blocks plus one outer block, hence three compression modules and 192 round nodes. R1 is an operation-level graph, not a fully expanded tensor network; no tensor contraction complexity or cryptanalytic result is claimed. Preregistration and status: ../05_VALIDATION/SHA256D_GRAPH_MODEL_PREREGISTRATION_R1.md.
