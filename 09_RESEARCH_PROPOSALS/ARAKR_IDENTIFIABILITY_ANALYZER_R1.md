# General Reconstruction and Identifiability Analyzer — Research Specification R1

**Proposal ID:** ARAKR-PROP-IDENT-001  
**Revision:** R1  
**Date:** 2026-12-13 (Europe/Budapest)  
**Status:** EXPERIMENTAL PROTOTYPE — EXHAUSTIVE REFERENCE + Z3 FINITE-INTEGER TOY ADAPTER IMPLEMENTED; PR AND MASTER CI PASS; INDEPENDENT REVIEW PENDING; CL-007 EXACT 32-BIT BIT-VECTOR FORWARD MODEL IMPLEMENTED; PR/MASTER CI PASS; INDEPENDENT REVIEW PENDING  
**Research basis:** CL-007 elimination/residual-map results and the general question of partial state recovery under information loss.  
**Governance:** This document does not open a research phase, create an agent, authorize training, or accept a final architecture. Kapitány retains those decisions.

## 1. Research question

Can a reconstruction system do more than return one possible original state? Can it determine, for a given observation, which state components are uniquely recoverable, which remain ambiguous, and which derived quantities are nevertheless uniquely determined?

**Proposed answer:** yes, for a specified forward model and observation, by analyzing the complete preimage set (the fiber) rather than one reconstructed candidate. There is no universal efficient decision procedure for arbitrary mathematical/program systems. The feasibility and complexity depend on the representation of the state space and the forward map.

## 2. Mathematical model

Let:

- X be the source-state space;
- Y be the observation/output space;
- F : X -> Y be the exact forward map;
- y in Y be the observed output.

The preimage fiber of y is:

    Fiber_F(y) = { x in X : F(x) = y }.

First ask whether a source state exists:

    Fiber_F(y) != empty.

If the fiber is empty, the observation is inconsistent with the declared model, inputs and assumptions. No reconstruction should be reported.

If the fiber is nonempty, it contains every source state compatible with the observation.

### 2.1 Unique recovery of a property

Let phi : X -> Z be any property, coordinate, tuple of coordinates, or derived quantity.

The property phi is uniquely recoverable from y exactly when:

    { phi(x) : x in Fiber_F(y) }

contains one element.

Equivalently:

    for all x1,x2 in X:
      F(x1)=y and F(x2)=y  implies  phi(x1)=phi(x2).

For a source vector x=(x1,...,xn), coordinate i is uniquely recoverable exactly when the projection of the fiber onto coordinate i is a singleton.

A set of coordinates I is jointly recoverable when the projection onto all coordinates in I is a singleton.

**Important:** individual coordinates can be ambiguous while a derived quantity is unique. For example, observing x1+x2 determines the sum but does not generally determine x1 or x2 separately.

## 3. Four distinct outputs of a reconstruction system

The implementation must never collapse these questions into one boolean:

1. **Feasibility:** does at least one source state satisfy F(x)=y?
2. **Candidate reconstruction:** can one compatible x be returned?
3. **Full inversion:** can the complete fiber be enumerated or represented?
4. **Identifiability:** is a selected property phi constant over the entire fiber?

Returning one valid candidate answers only question 2. It does not answer question 4.

The analyzer should classify a requested property as:

- UNIQUE — all compatible source states give the same property value;
- AMBIGUOUS — two compatible source states give different property values, with a witness pair;
- INCONSISTENT — the fiber is empty;
- UNKNOWN — resource limit, solver unknown, unsupported theory or incomplete model prevents a decision.

UNKNOWN must never be silently converted to UNIQUE.

## 4. Exact ambiguity decision query

For a fixed observation y and property phi, define the ambiguity query:

    exists x1,x2 in X such that:
      F(x1) = y
      F(x2) = y
      phi(x1) != phi(x2).

The query has an exact interpretation, provided the solver faithfully models F and phi:

- SAT: the model returns two admissible source states that disagree on phi. The property is AMBIGUOUS for this y.
- UNSAT, together with a separate proof that the fiber is nonempty: phi is UNIQUE for this y.
- UNKNOWN or resource exhaustion: the result remains UNKNOWN.

The feasibility query must be performed separately:

    exists x in X: F(x) = y.

For entire-state uniqueness, choose phi(x)=x or ask for x1 != x2.

For global injectivity, where y is not fixed, ask:

    exists x1,x2 in X:
      F(x1) = F(x2) and x1 != x2.

A satisfying assignment is a collision/non-injectivity witness for the declared function and domain. An UNSAT result establishes injectivity only if the formula exactly represents the complete declared domain and the solver has returned a sound proof/result.

## 5. CL-007 application

### 5.1 Domain and existing reconstruction

For the fixed-schedule, fixed-constant reduced-round SHA-256 compression map, define:

    R = Z/(2^32 Z).

The source chaining state is H in R^8 and the target output is C in R^8.

For r=1,2,3, the current elimination code constructs a candidate state from r free words:

    H_C(x), where x in R^r.

The reduced residual is:

    G_(r,C)(x) =
      first r coordinates of (C_r(H_C(x)) - C).

The implemented elimination equations satisfy the remaining 8-r output coordinates. Therefore, subject to the correctness and exhaustiveness of the elimination identities:

    C_r(H_C(x)) = C  iff  G_(r,C)(x) = 0.

Define the zero-residual solution set:

    S_(r,C) = { x in R^r : G_(r,C)(x) = 0 }.

The complete preimage fiber for this target is represented by:

    Fiber_(C_r)(C) = { H_C(x) : x in S_(r,C) }.

This is the key conversion from the eight-word preimage problem to a residual-domain problem. The existing 10,000-sample audit tests the reconstruction and residual identities; it does not enumerate S_(r,C).

### 5.2 Per-word recoverability

For state coordinate j in {0,...,7}, define:

    P_j(C) = { (H_C(x))_j : x in S_(r,C) }.

Then:

- P_j(C) empty: target C has no preimage under the declared reduced-round map;
- |P_j(C)| = 1: input word j is uniquely recoverable from C;
- |P_j(C)| > 1: input word j is ambiguous.

For any derived property phi(H), replace the projection with:

    P_phi(C) = { phi(H_C(x)) : x in S_(r,C) }.

This allows the analyzer to identify uniquely recoverable combinations even when individual state words are ambiguous.

### 5.3 Fixed-target collision query

For one fixed target C, a collision exists exactly when:

    exists x,z in R^r:
      G_(r,C)(x) = 0
      G_(r,C)(z) = 0
      x != z.

Because the free words are included in the reconstructed source state, distinct free-word tuples produce distinct H_C states.

A SAT result provides two distinct free-start chaining states with the same target C, subject to independent forward verification.

An UNSAT result for one particular C establishes only that this target has at most one preimage in the reduced map. It does not establish global injectivity.

For global injectivity/non-injectivity of C_r, use the direct two-state query:

    exists H1,H2 in R^8:
      C_r(H1) = C_r(H2)
      H1 != H2.

No r=3 collision is claimed by this proposal.

## 6. Solver and algebra backends

The analyzer should be backend-independent. Each backend must declare the exact theory it supports.

### A. Finite-width bit-vector backend

A bit-vector solver can represent each word as exactly 32 bits and model:

- addition/subtraction modulo 2^32;
- bitwise Boolean functions;
- rotations and shifts;
- fixed SHA-256 constants and message-schedule words;
- the elimination equations and residual functions.

No floating-point approximation is permitted in this backend.

The solver result must be cross-checked by the existing Python forward implementation. A SAT witness is not accepted until both candidate states are independently recompressed and compared across all eight output words.

### B. Linear modular backend

For a linear/affine map over R, ambiguity can be analyzed through the corresponding homogeneous modular system and its kernel.

R = Z/(2^32 Z) is not a field. Ordinary Gaussian elimination over a field must not be used as if every nonzero coefficient were invertible. Modular congruence methods, valuation-aware reduction or an appropriate Smith-normal-form formulation are required.

The linear backend does not automatically apply to the nonlinear SHA-256 round functions.

### C. Exhaustive finite-domain backend

For small finite domains, enumerate the complete fiber or all relevant projections. This is a useful correctness oracle for toy systems and small-word reduced models, not necessarily a practical path for 32-bit words.

### D. Unsupported or incomplete cases

If the model uses unrestricted program code, real arithmetic with unsupported predicates, stochastic semantics, or a solver theory that is not complete for the requested formula, the analyzer must return UNKNOWN unless a sound decision procedure is established.

## 7. General limitation: no universal efficient algorithm

For an explicitly represented finite state space and a computable forward map, exhaustive search gives a decision procedure in principle. It may be computationally infeasible when the state space is large.

For arbitrary programs or unrestricted computable functions, no general algorithm can decide all semantic properties. The proposal therefore does not promise a universal efficient reconstruction/identifiability solver.

The practical objective is a **model-aware analyzer** that:
- recognizes exact mathematical structure;
- selects a sound solver/backend;
- returns witnesses or proof-backed uniqueness results;
- distinguishes AMBIGUOUS from UNKNOWN;
- preserves assumptions, domains, and evidence provenance.

## 8. Proposed output contract

A future API may return a structured report such as:

    {
      "model_id": "...",
      "observation_id": "...",
      "domain": "...",
      "feasibility": "SAT | UNSAT | UNKNOWN",
      "candidate": "... optional one candidate ...",
      "properties": [
        {
          "name": "H[0]",
          "status": "UNIQUE | AMBIGUOUS | UNKNOWN",
          "value": "... only when established ...",
          "witness_pair": "... only when ambiguous ..."
        }
      ],
      "whole_state_unique": "YES | NO | UNKNOWN",
      "solver": "...",
      "solver_version": "...",
      "source_commit": "...",
      "formula_digest": "...",
      "execution_id": "...",
      "limitations": ["..."]
    }

A report is incomplete unless it records the exact source commit, model/domain assumptions, encoded formula, solver identity/version, execution status and witness/proof artifact.

## 9. Validation plan

Before coding the CL-007 backend:

1. **COMPLETED — reference model:** explicit finite-domain enumerator and toy maps with injective, many-to-one, no-preimage, and coordinate-ambiguous / derived-property-unique cases. See 05_VALIDATION/FINITE_STATE_FIBER_REFERENCE_MODEL_R1.md.
2. **COMPLETED — exhaustive classifications:** UNIQUE, AMBIGUOUS and INCONSISTENT verified against complete fibers. The exhaustive backend does not return UNKNOWN because it does not truncate or time out.
3. **COMPLETED — Z3 toy adapter:** bounded integer-domain model enumeration, property ambiguity and global injectivity queries implemented.
4. **COMPLETED — solver/exhaustive comparison:** PR #100 and post-merge master CI passed 138/138 tests. All complete Z3 fibers for observations 0,1,2 and empty-fiber observation 9 matched the exhaustive reference. See 05_VALIDATION/FINITE_FIBER_Z3_ADAPTER_R1.md.
5. **NEXT — independent review:** review Python/Z3 symbolic equivalence, SAT witness checking, formula semantics and provenance.
6. Implement CL-007 SHA-256 compression rounds using exact 32-bit bit-vector operations; compare the symbolic forward map against the Python reference on fixed vectors and deterministic test states.
7. Encode the existing CL-007 r=1 and r=2 fixed-target collision witnesses as bit-vector constraints. Require SAT and forward verification of returned states.
8. Only after the bit-vector forward model passes equivalence checks, run the r=3 fixed-target two-solution query. Preserve SAT/UNSAT/UNKNOWN and never treat timeout as proof.
9. Keep CL-031 OPEN and full CL-007 OPEN_NOT_PROVEN until a genuine collision witness or global proof is independently checked.

## 10. Current evidence and non-claims

- The r=1,2,3 Python reconstruction wrapper is implemented.
- The 10,000-sample-per-depth CL-007 reconstruction stress audit passes on master.
- The exhaustive finite-state reference backend and Z3 integer toy adapter are implemented; PR and master CI both passed.
- The Z3 adapter is not a SHA-256 bit-vector encoding.
- The toy-map comparison covers a nine-state domain only. It does not characterize any CL-007 solution fiber.
- The toy solver classifies a and b as AMBIGUOUS and their modular sum as UNIQUE for observation 1; the toy map is NONINJECTIVE with a verified witness.
- No per-word uniqueness classification has been established for a CL-007 SHA-256 target.
- No r=3 SHA-256 compression collision is established.
- No global injectivity result for the full 64-round compression map is established.

**Status:** EXPERIMENTAL PROTOTYPE — EXHAUSTIVE REFERENCE + Z3 FINITE-INTEGER TOY ADAPTER IMPLEMENTED; PR AND MASTER CI PASS; INDEPENDENT REVIEW PENDING; CL-007 BIT-VECTOR BACKEND NOT IMPLEMENTED.  
**Next gate:** independent review followed by an exact CL-007 bit-vector forward model. The r=1/r=2 collision witnesses are initial encoding-equivalence tests; the r=3 fixed-target query follows only after that gate.

## 11. Implementation update — finite reference backend

The first executable stage is now implemented:

- `04_IMPLEMENTATIONS/Python/finite_fiber.py` exhaustively indexes every state in an explicitly supplied finite Sequence and stores the complete preimage fibers.
- `04_IMPLEMENTATIONS/Python/finite_fiber_demo.py` demonstrates \(F(a,b)=(a+b)\bmod 3\) over \(\mathbb Z_3^2\).
- `05_VALIDATION/test_finite_fiber.py` covers the exact fibers, ambiguous coordinates with a unique derived sum, injective and many-to-one maps, a no-preimage observation, witness validity, and malformed inputs.

The reference backend is deliberately not called an SMT solver. Its exactness is conditional on the supplied finite domain being complete and the forward/property functions matching the declared model. The implementation uses no approximation and no external dependency.

Local execution: 13/13 tests passed. PR #97 Python Actions #49047311795 and post-merge master #49047389110 both completed SUCCESS with 126/126 unittest tests, including the 13 finite-fiber tests; the CL-007 10k stress audit passed at r=1,2,3 in both runs. PR CPU #49047311789 and master CPU #49047389160 passed Linux/GCC and Windows/MSVC jobs. Independent mathematical review remains pending. No CL-007 formula has been encoded; no r=3 collision or 64-round injectivity conclusion follows from this prototype.


## 12. Z3 solver adapter — finite toy-model equivalence stage

The second executable stage is implemented in:

- 04_IMPLEMENTATIONS/Python/finite_fiber_z3.py
- 04_IMPLEMENTATIONS/Python/finite_fiber_z3_demo.py
- 05_VALIDATION/test_finite_fiber_z3.py
- 05_VALIDATION/FINITE_FIBER_Z3_ADAPTER_R1.md

The adapter uses the pinned Python package z3-solver==5.5.0.0. It supports explicitly declared finite Cartesian products of integer domains. For each fixed observation it enumerates all Z3 models with blocking clauses, compares the complete sorted fiber against finite_fiber.py, and preserves UNKNOWN if model enumeration does not complete.

It additionally implements:
- scalar property ambiguity through a separate two-state query;
- global injectivity/non-injectivity over the declared finite domain;
- Python recomputation of every returned witness;
- SMT-LIB query text and SHA-256 formula digest in result metadata.

**Theory boundary:** this adapter uses Z3 integer arithmetic for the Z3 toy model over Z3 x Z3. It is not a bit-vector model of SHA-256 and is not evidence for CL-007. Corrected PR and master CI each passed 138/138 unittest tests and all four full fibers matched the exhaustive reference. Independent review of the Python/symbolic correspondence is still pending. The next technical stage is the exact CL-007 32-bit bit-vector model, with the r=1/r=2 collision witnesses used as initial formula-equivalence tests before attempting r=3.

**Preserved execution issue:** PR #99 Python Actions run #49048724111 failed before executing any solver query because the CI environment did not install the new Z3 dependency (ModuleNotFoundError: No module named z3). This is classified as TECHNICAL_FAILURE, not a scientific negative result. The source and test are retained. The corrected workflow pins z3-solver==5.5.0.0; PR #100 run #49049104264 and post-merge master run #49049108921 subsequently passed.


## 13. Corrected CI execution — exact toy-model equivalence PASS

PR #100 was merged at 0b4f6bdc129f71ac23aa05570b72eed33ba77130. The corrected dependency and demonstration step were executed on both the PR head and resulting master:

- PR Python Actions #49049104264: 138 tests, 0.735 s, OK.
- Post-merge master Python Actions #49049108921: 138 tests, 0.829 s, OK.
- All 12 tests in 05_VALIDATION/test_finite_fiber_z3.py passed in both runs.
- The demo compared the complete Z3 fibers with the exhaustive reference for four observations. All four comparisons returned MATCH; three targets had three preimages each; target 9 had no preimage.
- For target 1, the solver classified a and b as AMBIGUOUS and (a+b) mod 3 as UNIQUE.
- Global injectivity of the toy map was classified NONINJECTIVE, with the forward-verified witness ((1,1),(2,0)).

PR CPU #49049104245, post-merge master CPU #49049108847, PR SHA-02 #49049104205, PR CBlockHeader #49049104222 and PR TupleHash #49049104253 all passed.

The full run evidence, complete preimage sets, solver statuses, formula SHA-256 values and reproducible commands are recorded in 05_VALIDATION/FINITE_FIBER_Z3_ADAPTER_R1.md.

This validates the Z3 adapter against the exhaustive reference only for the declared finite integer toy models. Independent review remains pending. It is not evidence about the SHA-256 compression function, CL-007 r=3, or 64-round injectivity.


## 14. CL-007 32-bit bit-vector forward model — PR AND MASTER CI PASS; INDEPENDENT REVIEW PENDING

Implementation paths:

- 04_IMPLEMENTATIONS/Python/cl007_bitvector.py
- 04_IMPLEMENTATIONS/Python/cl007_bitvector_demo.py
- 05_VALIDATION/test_cl007_bitvector.py
- 05_VALIDATION/CL007_BITVECTOR_MODEL_R1.md

The module encodes the fixed-W/K free-start SHA-256 compression function using exact 32-bit Z3 bit-vectors. Forward evaluation was compared against the Python reference with seed 20261213:
- r=1: 6 states, PASS;
- r=2: 6 states, PASS;
- r=3: 6 states, PASS;
- r=64: 2 states, PASS.

PR #102 Python Actions #49050227988 and post-merge master #49050310446 both passed 147/147 tests. The demo also passed on both. PR CPU #49050228145 and master CPU #49050310448 passed Linux/GCC and Windows/MSVC.

The archived r=1/r=2 alternate states were explicitly pinned in the fixed-target query tests. Both queries returned ALTERNATE_PREIMAGE_FOUND and the states passed symbolic and Python recompression. This is formula acceptance of existing witnesses, not a new unconstrained collision discovery.

The demo explicitly reports:
- R3_COLLISION_SEARCH: NOT RUN.
- 64_ROUND_INJECTIVITY_QUERY: NOT RUN.

Current boundary: this is fixed-W/K free-start compression, not a SHA-256 digest/message collision. It does not expand the message schedule. PR/master CI validates tested forward states, not a universal proof over all 2^256 chaining states. Independent review remains pending.

Full execution records, formula hashes, full source URLs and reproduction commands are in 05_VALIDATION/CL007_BITVECTOR_MODEL_R1.md.

Next gates:
1. independent review of the Python/BitVec model and query semantics;
2. unconstrained r=1/r=2 fixed-target alternate-preimage queries, preserving SAT/UNSAT/UNKNOWN;
3. only then the r=3 fixed-target two-state query;
4. the 64-round global injectivity query remains a separate proof/search line.

No r=3 collision or 64-round injectivity result is established.