# CL-007 r=3 Fixed-Target Reduced-Residual R1 — Validation Protocol

**Experiment ID:** ARAKR-CL007-R3-FIXED-TARGET-RESIDUAL-20261214  
**Status before execution:** PREREGISTERED / IMPLEMENTED ON BRANCH / EXECUTION PENDING  
**Classification:** FIXED-TARGET SYMBOLIC SEARCH; not a full SHA-256 collision or security experiment

## Frozen question

For one fixed padded-abc schedule and one target C0=C3(H0), does the exact r=3 free-start compression map have a second preimage of that target? H0 and the known free tuple x0=(e,f,g) are frozen in the preregistration. The solver searches the entire three-word free-tuple domain except x0.

## Exact reduction

The existing r=3 elimination reconstruction H_C(e,f,g) satisfies output coordinates 3 through 7 for every target C and every free tuple. The reduced residual is the first three output discrepancies:

G_(3,C)(e,f,g) = (C3(H_C(e,f,g))[0:3] - C[0:3]) mod 2^32.

The solver asserts G_(3,C0)=0 and excludes x0. Exactly three 32-bit symbolic variables are declared: 96 bits. This is an exact elimination-based representation, not a heuristic search-space restriction. Separate tests compare the new symbolic reconstruction to the existing Python reconstruction and verify the residual identity.

## Acceptance and interpretation

- SAT: a second free tuple is reconstructed to H1 != H0 and all eight C3 output words match C0 under the Python reference, the independent round implementation and the Z3 BitVec forward model.
- UNSAT: no alternate preimage for this one fixed target/schedule/r=3, conditional on model and solver correctness; not a general r=3 injectivity theorem.
- UNKNOWN/timeout: INCONCLUSIVE. It is neither UNSAT nor evidence for injectivity/non-injectivity.
- Technical failure: failed reconstruction identity, formula-scope mismatch, failed witness verification or corrupted artifact.

## Reproduction

The single registered query uses Z3 5.5.0, timeout exactly 60,000 ms and a deterministic fixed target. The runner archives SMT-LIB, JSON result and manifest with source revision, target, known state, solver version, configured timeout, elapsed time and SHA-256 hashes. The workflow is gated by a dedicated commit-message marker; routine pushes and PR validation do not repeat the solver query.

## Independent constraints and 2-adic boundary

The accompanying scalar congruence routine exactly solves isolated equations over Z/(2^n Z). It does not derive new SHA constraints. The Smith-diagonal helper consumes a supplied diagonal form; no general Smith normal form algorithm is implemented. No result from a scalar/diagonal subproblem may be used to prune a SHA solver until the relevant algebraic identity has been independently proven and tested. Naive low-bit lifting is not valid for the full SHA-256 round function because rotations and Boolean operations cross bit positions.

## Non-claims

- No result about all r=3 targets or all message schedules.
- No full 64-round SHA-256 compression injectivity result.
- No SHA-256 digest collision, SHA-256d collision, arbitrary preimage, Bitcoin exploit or ECDLP result.
- No general Smith normal form implementation.
- No external independent proof review claimed.
