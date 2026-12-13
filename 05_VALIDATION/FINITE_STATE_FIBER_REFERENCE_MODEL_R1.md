# Finite-State Preimage-Fiber Reference Model R1

**ID:** ARAKR-FINITE-FIBER-MODEL-R1  
**Status:** IMPLEMENTED — LOCAL, PR CI AND MASTER CI PASS; INDEPENDENT REVIEW PENDING  
**Scope:** Exact exhaustive analysis of explicitly enumerated finite domains.  
**Dependency:** Python standard library only.

## 1. Purpose

This is the first executable reference backend for the general reconstruction and identifiability work. Its purpose is to establish a complete, inspectable answer on a small finite model before implementing an SMT/bit-vector backend for CL-007.

It is an exhaustive oracle, not a heuristic solver. The complete domain is supplied explicitly as a finite Sequence; the forward function is evaluated exactly once for each state; every state is assigned to its output fiber.

## 2. Mathematical contract

Let the explicitly supplied finite domain be \(X\), and let \(F:X\to Y\) be a deterministic forward map. For each observed output \(y\), the implementation constructs:

\[
\operatorname{Fiber}_{F}(y)=\{x\in X:F(x)=y\}.
\]

The full fiber is returned, not one candidate. For each requested property \(\phi\), the implementation evaluates:

\[
P_\phi(y)=\{\phi(x):x\in\operatorname{Fiber}_{F}(y)\}.
\]

The exact classification is:

- UNSAT / INCONSISTENT: the complete fiber is empty.
- SAT + UNIQUE: exactly one state is in the fiber.
- SAT + AMBIGUOUS: at least two states are in the fiber.
- Property UNIQUE: the property has exactly one value over the complete fiber.
- Property AMBIGUOUS: at least two distinct property values occur; a witness pair is returned.

The exhaustive backend does not return UNKNOWN: it has no timeout, truncation or partial-enumeration mode. UNKNOWN remains mandatory for future incomplete solver executions and must not be inferred from this backend.

## 3. Executed toy model

The demonstration uses:

\[
X=\mathbb Z_3\times\mathbb Z_3,\qquad
F(a,b)=(a+b)\bmod 3.
\]

The complete domain contains nine states. Each of the three outputs has exactly three preimages:

| Output \(y\) | Complete preimage fiber |
|---:|---|
| 0 | \((0,0),(1,2),(2,1)\) |
| 1 | \((0,1),(1,0),(2,2)\) |
| 2 | \((0,2),(1,1),(2,0)\) |

For every output, both coordinates \(a\) and \(b\) are ambiguous, but the derived property \((a+b)\bmod 3\) is uniquely determined by the observation. This explicitly exercises the distinction between state ambiguity and property identifiability.

Additional tests cover an injective map, a many-to-one map with a collision witness, an output with no preimage, and invalid domain/output/property inputs.

## 4. Implementation

- 04_IMPLEMENTATIONS/Python/finite_fiber.py — generic exhaustive indexing, full-fiber retrieval, property classification and global injectivity witness.
- 04_IMPLEMENTATIONS/Python/finite_fiber_demo.py — reproducible Z3 x Z3 demonstration.
- 05_VALIDATION/test_finite_fiber.py — unit tests.

The input domain must be an explicit finite Sequence. States, outputs and property values must be hashable. Duplicate domain states and unhashable values are rejected rather than silently normalized. The fiber mapping is exposed read-only.

## 5. Complexity and limits

For N=|X|, building the index requires N forward evaluations and O(N) storage. It is intended only for small, explicitly enumerable domains.

This implementation does not:
- model SHA-256 word operations;
- reduce or approximate a 32-bit SHA-256 state;
- contain an SMT solver;
- establish any CL-007 collision or injectivity result;
- prove that a later solver backend is correct.

Its role is to provide a ground-truth finite reference against which a future solver can be compared on exactly the same toy models.

## 6. Reproduction

From the repository root:

Commands:

    PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest -v 05_VALIDATION.test_finite_fiber
    PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/finite_fiber_demo.py


Local development execution: 13/13 tests passed. PR #97 Python Actions run #49047311795 and post-merge master run #49047389110 both completed SUCCESS with 126/126 unittest tests, including these 13 tests; the CL-007 10k stress audit also passed at r=1,2,3 in both runs. CPU Linux/GCC and Windows/MSVC smoke jobs passed on PR run #49047311789 and master run #49047389160. Independent mathematical review remains pending.

## 7. Next gate

Implement a solver adapter for the same finite toy models, compare feasibility, complete fibers, collision witnesses and property classifications with this exhaustive reference, and preserve UNKNOWN for all incomplete solver outcomes. Only after equivalence is demonstrated should a CL-007 bit-vector formula be introduced.
