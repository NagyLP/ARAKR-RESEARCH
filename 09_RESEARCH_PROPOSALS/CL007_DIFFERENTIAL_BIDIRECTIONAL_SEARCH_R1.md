# CL-007 Differential and Bidirectional Search R1

**Document ID:** ARAKR-CL007-DIFF-BIDIR-R1  
**Date:** 2026-12-13 (Europe/Budapest)  
**Classification:** MATHEMATICAL DERIVATION + EXPERIMENTAL IMPLEMENTATION  
**Base revision:** e311899e13a2d9c2cc8234a02bf42f0eea0146fb  
**Branch:** research/cl007-differential-bidirectional-r1  
**Authority:** Kapitány retains phase-opening, agent-creation and final-architecture decisions.

## 1. Purpose

This research line adds three connected but distinct mechanisms to the existing CL-007 work:

1. exact finite-difference evaluation for the fixed-W/K SHA-256 compression map;
2. a T3-constrained differential two-state query;
3. a symbolic bidirectional working-state model with an explicit round midpoint.

The intent is to exploit already-derived structure instead of searching the full chaining-state space without constraints.

This is not a SHA-256 digest-preimage attack, not a message-recovery method and not a claim that the full 64-round compression map is non-injective.

## 2. Existing mathematical model

For fixed schedule words W and SHA-256 constants K, let:

- H be an eight-word 256-bit chaining state;
- P_r(H) be the working state after r SHA-256 rounds, without feed-forward;
- C_r(H) be the eight-word compression output after feed-forward.

All word arithmetic is in R = Z/(2^32 Z):

    C_r(H) = H + P_r(H)  in R^8.

The existing implementation provides:
- forward and inverse fixed-W/K round operations;
- fixed-schedule working-state inversion;
- exact r=1,2,3 elimination maps and reduced residuals;
- an exact 32-bit Z3 BitVec forward compression model.

See:
- ../04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py
- ../04_IMPLEMENTATIONS/Python/cl007_elimination.py
- ../04_IMPLEMENTATIONS/Python/cl007_bitvector.py
- ../04_IMPLEMENTATIONS/Python/sha256_round_inverse.py
- CL007_MULTIRC_STRUCTURAL_THEOREMS_R1.md
- CL007_MULTIRC_ELIMINATION_CASCADE_R1.md

## 3. Why ordinary partial derivatives are not the right tool

SHA-256 is a finite bit-vector map, not a differentiable real-valued map. Its operations include:
- addition modulo 2^32;
- XOR, AND and NOT;
- fixed rotations and shifts;
- the nonlinear Choose and Majority functions.

A real-valued partial derivative does not preserve the exact semantics of these operations and cannot directly characterize SHA-256 preimages.

Two exact finite-difference notions are useful, and they must not be conflated.

### 3.1 Modular/additive difference

For word vectors x,y in R^8:

    Delta_add(x,y) = y - x  (mod 2^32), coordinate-wise.

This is the difference convention used by the T3 additive subgroup and by the feed-forward equations.

### 3.2 One-bit Boolean derivative

For a single input bit indexed by word j and bit k, define the exact Boolean derivative of a vector-valued map F:

    D_(j,k) F(H) = F(H) XOR F(H XOR e_(j,k)).

Here e_(j,k) is zero in every word except word j, where it has bit k set. The implementation measures this both for the working-state permutation P_r and for the feed-forward compression map C_r.

This is the discrete/Boolean analogue worth using when the perturbation is a bit flip. It is not a real partial derivative and it is not the additive T3 difference parameterization. The Boolean derivative is a local finite-difference diagnostic; by itself it does not solve a preimage or collision problem.

Implementation: `04_IMPLEMENTATIONS/Python/cl007_differential.py::boolean_derivative`. The test compares it with direct forward evaluation for selected words/bits and r=1,3.

### 3.3 XOR/Boolean difference

For word vectors x,y:

    Delta_xor(x,y) = x XOR y.

This tracks bit flips and is useful for Boolean/differential cryptanalysis. It is not interchangeable with modular subtraction. For example:

    x = 0x7fffffff
    y = 0x80000000

then y-x modulo 2^32 is 0x00000001, whereas x XOR y is 0xffffffff.

The implementation exposes both measurements and labels them explicitly.

## 4. Exact collision-difference identity

Let H2 = H1 + Delta in R^8. Then:

    C_r(H2) - C_r(H1)
      = [H1 + Delta + P_r(H1 + Delta)] - [H1 + P_r(H1)]
      = Delta + P_r(H1 + Delta) - P_r(H1).

Therefore:

    C_r(H1) = C_r(H1 + Delta)

if and only if:

    P_r(H1 + Delta) - P_r(H1) = -Delta  (mod 2^32).

Equivalently define the exact differential residual:

    D_r(H,Delta) = P_r(H + Delta) - P_r(H) + Delta.

Then:

    D_r(H,Delta) = 0  iff  C_r(H) = C_r(H + Delta).

This is an exact equivalence, not a probability approximation or a linearization.

The evaluator in cl007_differential.py computes the two working states, modular difference, XOR difference, differential residual and both compression outputs. It checks that the residual equals the compression-output difference.

## 5. T3-constrained differential domain

The existing structural derivation T3 states that any collision difference for r<=3 must lie in the following additive subgroup of R^8:

- r=1: (d,-d,d,-d,e,-e,e,-e), with two free 32-bit words;
- r=2: (a,b,-a,-b,e,f,-e,-f), with four free 32-bit words;
- r=3: (a,b,c,-a,e,f,g,-e), with six free 32-bit words.

This is an additive subgroup of (Z/(2^32 Z))^8, not a vector subspace over F2.

The T3 parameterization is a necessary restriction on collision differences. It does NOT imply that every parameter choice is realized by a collision.

The query in cl007_differential.py introduces:
- one arbitrary 256-bit state H;
- the 2r free words parameterizing Delta;
- the exact 32-bit equation P_r(H+Delta)-P_r(H)=-Delta;
- an explicit nonzero-Delta constraint.

A SAT result is accepted only after:
1. reconstructing Delta from the model parameters;
2. reconstructing H2=H+Delta modulo 2^32;
3. checking H1 != H2;
4. recomputing both compression outputs with the Python reference;
5. confirming that all eight output words are equal.

An UNSAT result applies only to the exact fixed schedule, round count and formula that were executed. Since T3 is a necessary collision-difference restriction, a sound UNSAT result for the full T3-constrained domain would exclude collisions for that specified reduced-round map and schedule. It does not decide the 64-round case.

An UNKNOWN result, timeout or resource exhaustion remains UNKNOWN.

## 6. Bidirectional midpoint equation

Each fixed-W/K working-state round is bijective. Therefore P_r is bijective for a fixed schedule.

For a fixed compression target C, any candidate initial chaining state H must satisfy:

    P_r(H) = C - H.

Choose a midpoint m, where 0 <= m <= r. Let P_(0:m) denote the first m working-state rounds and P_(m:r) denote the suffix. Then a candidate H is a preimage exactly when:

    P_(0:m)(H) = P_(m:r)^(-1)(C-H).

The left side is computed forward from H. The right side starts from the final working state C-H and inverts the suffix rounds back to the same midpoint.

The new cl007_bidirectional.py module encodes this equation with exact 32-bit Z3 BitVec operations. It supports every split m from 0 to r, including the boundary cases:
- m=0: compare H with the fully inverted final working state;
- m=r: compare the full forward working state with C-H.

For every SAT candidate, the solver result is rechecked by:
- Python compression against the fixed target;
- full Python inverse-schedule recovery;
- independent forward and backward Python midpoint calculations.

### 6.1 Important complexity limitation

This midpoint equation is an exact reformulation, not an automatic classical meet-in-the-middle speedup. The same unknown H appears on both sides because the final working state is C-H. The two halves are not independent searches over separately known endpoint spaces.

A split may help a solver through formula structure, propagation or decomposition, but this must be measured against the direct forward formula. No asymptotic speedup is claimed.

## 7. Two-worker / two-AI architecture proposal

The proposed separation is by mathematical responsibility, not by trust in AI-generated answers.

**Worker A — input/forward side**
- generates or evaluates H and Delta candidates;
- computes P_m(H) and P_m(H+Delta);
- investigates modular carries and XOR-difference patterns;
- emits exact candidate constraints and provenance.

**Worker B — output/backward side**
- starts from the final working-state condition C-H;
- applies inverse fixed-W/K rounds;
- generates midpoint constraints and checks consistency with the forward side;
- emits exact candidate constraints and provenance.

**Deterministic referee**
- owns the canonical 32-bit model and fixed schedule;
- checks both workers' proposed constraints;
- executes Z3 or other exact solver backends;
- verifies every SAT witness through the independent Python forward map;
- preserves SAT/UNSAT/UNKNOWN without promotion.

AI workers may suggest decompositions or candidate constraints. They are not cryptographic or mathematical proof oracles. No separate agent has been created or activated by this proposal.

## 8. Search strategy and experiment order

Recommended sequence:

1. Run regression tests for the modular/XOR difference distinction and the exact identity D_r(H,Delta)=C_r(H+Delta)-C_r(H).
2. Validate the T3 parameterization against the archived r=1/r=2 collision pairs. This is formula acceptance for known witnesses, not discovery.
3. Execute an unconstrained T3 differential query for r=1 and r=2 as solver-control experiments, with schedule and formula hashes archived.
4. Benchmark bidirectional midpoint splits against the direct fixed-target forward formula on the same target, schedule and solver limit.
5. Only after independent review and control experiments, consider the r=3 T3-constrained differential query and the r=3 fixed-target two-solution residual query.
6. Keep the 64-round compression injectivity problem separate. T3 is only derived for r<=3.

Do not infer r=3 collision existence from the generic 2^48 birthday heuristic, from the size of the T3 subgroup, or from the r=1/r=2 counterexamples.

## 9. Complexity quantities — distinct search spaces

These counts refer to different parameterizations and must not be conflated:

| Object | Domain size / heuristic | Interpretation |
|---|---:|---|
| r=3 residual input x | 2^96 | Domain of G_(3,C); generic birthday scale 2^48 under heuristic assumptions |
| r=3 T3 difference Delta | 2^192 | Cardinality of the necessary collision-difference subgroup; not a count of collisions |
| Full chaining state H | 2^256 | Candidate state domain for fixed-target compression preimage |
| Two independent chaining states | 2^512 | Naive ordered state-pair domain before equality/difference constraints |

The 2^48 figure is a generic birthday heuristic for a 96-bit residual domain. It is not a demonstrated runtime, it does not guarantee a collision for the particular residual map, and it is not directly comparable to the 2^192 T3 difference-set cardinality.

No wall-clock estimate is made without a measured throughput artifact, exact hardware/software environment and collision-detection overhead.

## 10. Bitcoin key recovery is a separate mathematical workstream

Bitcoin public-key derivation over secp256k1 is:

    Q = dG.

Given G and Q, recovering d is the elliptic-curve discrete logarithm problem (ECDLP). This is not SHA-256 inversion. Address decoding, public-key-hash preimage search and ECDLP are three different tasks; see BITCOIN_ECDLP_AND_POINCARE_DISTINCTION_R1.md.

The Poincare conjecture concerns the topology of closed simply connected three-dimensional manifolds and their identification with the 3-sphere. It is not a statement about elliptic-curve groups or discrete logarithms.

## 11. Implementation and evidence status

New files in this branch:
- 04_IMPLEMENTATIONS/Python/cl007_bidirectional.py
- 04_IMPLEMENTATIONS/Python/cl007_differential.py
- 05_VALIDATION/test_cl007_differential_bidirectional.py

The test module is picked up by the existing Python unittest discovery step; no workflow change is required because the workflow discovers every test_*.py file under 05_VALIDATION.

Before the GitHub Actions run completes, implementation status is BRANCH-COMMITTED / CI-PENDING. Formula-acceptance tests pin existing r=1/r=2 witnesses and must not be described as unconstrained discoveries.

Independent mathematical review remains pending. The full 64-round compression injectivity question remains OPEN_NOT_PROVEN. This proposal does not open SHA-03, authorize ARAKR training, create/activate agents or accept a final architecture.
