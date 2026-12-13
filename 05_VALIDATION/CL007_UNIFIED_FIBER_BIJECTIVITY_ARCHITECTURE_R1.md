# CL-007 Unified Preimage-Fiber and Bijectivity Architecture R1

**Architecture ID:** ARAKR-CL007-UNIFIED-FIBER-R1  
**Parent models:** ARAKR-FINITE-FIBER-R1; ARAKR-CL007-ELIMINATION-R1; ARAKR-CL007-BITVECTOR-R1  
**Status:** IMPLEMENTED ON RESEARCH BRANCH; PR/CI VALIDATION PENDING AT INITIAL COMMIT  
**Authority:** Kapitány's explicit scoped authorization, 2026-12-13  
**Scope:** Fixed-schedule, free-start SHA-256 compression maps; no SHA-03, ARAKR training or final-architecture acceptance.

## 1. Purpose

The system is being unified around the complete preimage fiber of a deterministic map rather than treating collision search, target inversion and solver output as unrelated tasks.

For a finite map \(F:X\to Y\) and fixed target \(y\), define:

\[
\operatorname{Fib}_F(y)=\{x\in X:F(x)=y\},\qquad
N_F(y)=|\operatorname{Fib}_F(y)|.
\]

The target-level mathematical outcomes are:

- ZERO: \(N_F(y)=0\).
- UNIQUE: \(N_F(y)=1\).
- MULTIPLE: \(N_F(y)\ge 2\).
- UNKNOWN: the available computation has not determined the exact count.

Two verified distinct witnesses are sufficient for MULTIPLE even if the remaining search is incomplete. ZERO and UNIQUE require a complete enumeration or an exact proof excluding every remaining candidate. One found witness followed by timeout is UNKNOWN, with a lower bound of one.

For a finite map whose input and output sets have equal cardinality, global injectivity, global surjectivity and bijectivity are equivalent. CL-007 uses \(X=Y=(\mathbb Z/2^{32}\mathbb Z)^8\), so an injectivity proof over the complete fixed-schedule state domain would establish bijectivity for that schedule.

A fixed-target UNIQUE result is not a global injectivity proof. A fixed-target MULTIPLE result is a global non-injectivity witness for the same map/schedule/depth. These scopes must never be conflated.

## 2. Shared solver result contract

Implementation: 04_IMPLEMENTATIONS/Python/solver_result.py.

The contract stores:
- exact target and distinct retained preimage witnesses;
- mathematical classification: ZERO / UNIQUE / MULTIPLE / UNKNOWN;
- raw solver status: SAT / UNSAT / UNKNOWN / EXHAUSTIVE / NOT_RUN;
- search completeness;
- count lower bound;
- UNKNOWN reason, formula SHA-256 and exact scope.

The global two-state adapter separately reports BIJECTIVE / NON_BIJECTIVE / UNKNOWN. BIJECTIVE is accepted only when the query covers the entire pair domain and equal finite input/output cardinality is an explicit assumption. NON_BIJECTIVE requires two distinct input witnesses. A modified or constrained query cannot be promoted to a complete-domain result.

Solver status and mathematical classification are separate dimensions. In particular:
- UNKNOWN/timeout is not ZERO, UNIQUE, UNSAT or evidence of injectivity.
- SAT with one candidate is not UNIQUE until all other candidates have been excluded.
- SAT with two independently verified candidates is MULTIPLE.
- UNSAT for a formula excluding a known preimage means no alternate preimage for that target, not that the target itself has no preimage.
- A formula hash identifies the exact encoded query, not the truth of its modelling assumptions.

## 3. Pattern-derived solver restriction gate — mandatory

Every newly observed pattern that is proposed as a solver constraint must first become a separate mathematical claim with:
1. exact map, domain, range, arithmetic and fixed parameters;
2. full statement of the proposed necessary or sufficient condition;
3. derivation/proof, including direction of implication;
4. counterexample search or boundary checks appropriate to the claim;
5. separate implementation-equivalence tests;
6. review status and explicit limitations.

Only after that gate may the condition constrain a search formula. A necessary condition may reduce the candidate domain only if it is proved necessary for every solution in the declared scope. A sufficient condition may support witness construction but must not be used as if it were necessary. Empirical pattern frequency, sample agreement, a passing regression test or an UNKNOWN solver result is not a proof of a universal restriction.

This gate is a project-wide research rule. It does not assert that every current structural condition has independent external review; existing T1-T5 and T3 review limitations remain visible.

## 4. Fixed-point tracking

For the fixed-schedule SHA-256 working-state permutation \(P_r\) and compression map

\[
C_r(H)=H+P_r(H)\pmod {2^{32}},
\]

a fixed point satisfies \(P_r(H_r^*)=0\). Since each fixed-\(W,K\) working-state round is bijective, \(P_r\) is bijective, hence:

\[
H_r^*=P_r^{-1}(0)
\]

is unique for each fixed schedule and round depth.

Implementation: 04_IMPLEMENTATIONS/Python/cl007_fixed_point_tracker.py.

The tracker computes and forward-verifies the point at requested round depths, defaulting to r=0..64. It records the eight-word state, zero working output, compression output and exact schedule prefix. Schedule comparisons retain modular and XOR deltas separately.

A sequence \(H_0^*,\ldots,H_{64}^*\) is a depth-indexed family of fixed points of different maps \(C_r\), not an orbit of one fixed map. For one unchanged schedule and a fixed round count, there is exactly one fixed point; there are no multiple branches of fixed points within that same model. Branching/continuation language is reserved for parameterized families (such as schedule perturbations or a future model whose fixed-point count can change).

The target-specific query \(C_r(H)=H_r^*\), \(H\ne H_r^*\), tests whether the fixed-point output has a second preimage. UNSAT proves uniqueness only for that target/schedule/depth.

## 5. Differential structure analysis

SHA-256 acts on finite 32-bit words. Its modular additions, XOR/AND/NOT, rotations, Choose and Majority operations do not define the usual differentiable real map. A real-valued partial derivative or ordinary real Jacobian is therefore not a direct proof tool for this bit-vector map.

Implementation: 04_IMPLEMENTATIONS/Python/cl007_structure_analyzer.py, built on the existing cl007_differential.py.

The analyzer separates:
- additive modular difference: \(F(H+\Delta)-F(H)\pmod{2^{32}}\);
- XOR difference: \(F(H)\oplus F(H\oplus\delta)\);
- first-order Boolean derivative for one input bit;
- higher-order Boolean finite differences, computed as XOR over all subsets of selected bit flips;
- sparse rows of the local 256-by-256 bit-influence matrix.

These are exact finite differences for the declared input and fixed schedule. They are state-dependent diagnostics. Local bit influence, even if every one-bit perturbation changes the output, does not rule out a multi-bit collision and does not establish injectivity.

## 6. Two-way bijectivity and fiber search

The shared orchestration is 04_IMPLEMENTATIONS/Python/cl007_bijectivity_search.py.

The forward direction asks for distinct \(H_1,H_2\) with \(C_r(H_1)=C_r(H_2)\). A fully verified pair proves NON_BIJECTIVE for that map scope.

The reverse direction fixes an output \(C\) and searches the complete fiber \(C_r(H)=C\). The direct bit-vector encoding and midpoint/bidirectional encoding are run against the same target. Contradictory SAT/UNSAT outcomes are retained as a model/encoding failure requiring investigation; they are not reconciled by choosing the preferred answer.

For a compression preimage:

\[
P_r(H)=C-H.
\]

For a split after m rounds:

\[
P_m(H)=P_{m:r}^{-1}(C-H).
\]

This is an exact midpoint reformulation. It is not assumed to be a classical meet-in-the-middle speedup: both sides still depend on the same unknown initial state. Any claimed speedup requires a measured comparison on the same domain, solver version, hardware and timeout, with formula hashes and identical acceptance checks.

## 7. r=3 reduced residual-fiber search

The existing elimination result reduces one fixed-target r=3 preimage problem to:

\[
G_3:(\mathbb Z/2^{32}\mathbb Z)^3\to
(\mathbb Z/2^{32}\mathbb Z)^3.
\]

The input \(x=(e,f,g)\) contains 96 bits. A target \(C^*\) with known preimage \(H_0\) gives a known root \(x_0\). The new query asks for:

\[
\exists x\ne x_0:\quad G_3(x)=0.
\]

Implementation: 04_IMPLEMENTATIONS/Python/cl007_r3_residual_search.py. The model reconstructs the full eight-word state symbolically, constrains only the three residual coordinates, and verifies any SAT candidate against all eight output words using both the project reference and the separate sha256_round_inverse round implementation.

The initial preregistered target is \(C^*=C_3(0;W_{abc})\), where \(H_0=0\) and \(W_{abc}\) is the canonical padded-abc schedule prefix. This is one target-specific fiber experiment. SAT proves a collision for the fixed r=3 map; UNSAT proves uniqueness only for this one target; UNKNOWN is inconclusive. It does not replace the global r=3 T3-constrained collision query or prove global r=3 injectivity.

Preregistration: 05_VALIDATION/CL007_R3_FIXED_TARGET_FIBER_PREREGISTRATION_R1.md. Runner: 04_IMPLEMENTATIONS/Python/cl007_r3_residual_demo.py. The dedicated workflow step is gated by the exact experiment branch and commit-message marker so later documentation commits do not silently repeat the search.

## 8. r=64 global investigation

The existing unrestricted global query remains the reference complete-pair formulation for one fixed full padded-abc schedule:

\[
\exists H,\Delta\ne0:
P_{64}(H+\Delta)-P_{64}(H)=-\Delta.
\]

It uses 512 symbolic input bits and imposes no T3 restriction. The latest recorded five-minute run returned UNKNOWN/timeout with the same formula SHA-256 as the 60-second baseline. That result is INCONCLUSIVE. It is neither UNSAT nor evidence for injectivity or non-injectivity.

This development adds a shared result layer, fixed-point target probes, differential structure diagnostics and direct/midpoint fiber comparison. It does not claim that these additions solve the global r=64 query or improve its runtime. Any new r=64 solver strategy must have a separate model/encoding review and preregistration before execution; merely extending the timeout is not an accepted strategy change.

## 9. Validation and evidence limits

Unit tests are regression and model-equivalence controls. They do not independently certify the structural theorems. Any solver SAT witness must pass full-output recompression and independent forward checks. Any UNSAT claim is bounded by the exact formula, model, schedule, target and finite domain. Any UNKNOWN result remains unresolved.

The exact branch CI run, solver experiment run, artifact IDs, formula hashes and ZIP/file checksums are recorded only after GitHub Actions returns them. Missing values remain NOT_RECORDED. The architecture is not a final accepted ARAKR architecture; it is a scoped CL-007 research implementation.

## 10. Validation snapshot — 2026-12-13, commit f715

**Python workflow:** #49164341506 SUCCESS; 212 unit tests in 2.106 s; finite-fiber Z3 demo and BitVec forward audit passed.  
**CPU workflow:** #49164341610 SUCCESS; Linux/GCC and Windows/MSVC build/smoke.  

**Additional reduced-round findings:** the unpinned T3 differential query found a new r1 collision (40.192 ms; formula SHA dc1061c3b4e4bfde7d909eae9243d01320300c4b96d9d7c98b008fcf925d1a66) and a new r2 collision (5885.122 ms; formula SHA bf3f9dbd4682bd6c39243b3dab3bc0a04471e02946db363212a2cb48c7eabbea). Both passed the separate Python round implementation and Z3 BitVec forward recomputation. These results remain fixed-schedule, free-start, reduced-round compression witnesses only; independent mathematical review is pending.

**Unresolved searches:** four direct/midpoint target queries at r1/r2 returned UNKNOWN/timeout at 10 s; the r3 T3 collision query returned UNKNOWN/timeout at 60 s; the unrestricted full r64 query returned UNKNOWN/timeout at 64,280.412 ms, complete_domain_query=true, formula SHA unchanged at c246312cff994200e86a0c3647400d116525d6cdf3c8f316000f191fa9b9d3aa. None of these UNKNOWN outcomes is UNSAT or evidence of injectivity.

**Artifacts and checksums:** differential #16696799792 sha256:b5ef86849cffd40523cf57de0cebd42b986ef2b424fdb6c25f0bb0cdbc47af83; global r64 #16697765383 sha256:e3588fbed92b22f704525489176644782354a722a7ac72308d9c54e90c351c8a; ISR01 trace #16697087248 sha256:7e2ff689302e887d74d00c96977e3c4b21dc1fde4de80e07c63ee4961ac2ec07. ZIP checksums were recomputed locally and matched GitHub artifact digests. The r64 SMT-LIB formula is 719,331 bytes and its internal formula hash matches the JSON and manifest.

**r3 fixed-target 96-bit experiment:** not executed in this commit because the one-time workflow marker was absent. Its frozen preregistration remains active; no outcome is asserted. The next explicitly marked branch commit must trigger it before this architecture record can be called experiment-complete.
