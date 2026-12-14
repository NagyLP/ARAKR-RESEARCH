# CL-007 2-Adic Linear Elimination Notes — R1

**Document ID:** ARAKR-CL007-2ADIC-LINEAR-R1  
**Classification:** DERIVATION / MATHEMATICAL METHOD SPECIFICATION  
**Status:** Scalar congruence routine implemented; matrix Smith reduction is specified but not yet implemented or independently reviewed.

## 1. Why the coefficient ring matters

SHA-256 word additions are performed in R_n = Z/(2^n Z), with n=32. This is not a field. In particular, 2 has no multiplicative inverse in R_n. Multiplication by 2 is not injective:

2x = y (mod 2^n) is solvable exactly when y is divisible by 2, and then has exactly two solutions modulo 2^n. For n=32 the two solutions differ by 2^31.

More generally, for a scalar congruence:

a x = b (mod 2^n),

define the truncated 2-adic valuation v=min(v_2(a),n).

If a=0 modulo 2^n, then the equation has no solution unless b=0; in that case every residue is a solution. If v<n, write a=2^v u with u odd. The equation is solvable iff 2^v divides b. After dividing by 2^v, u is a unit modulo 2^(n-v), so there is one solution modulo 2^(n-v), with exactly 2^v lifts modulo 2^n:

x = x0 + k*2^(n-v), for 0 <= k < 2^v.

This is the exact branch multiplicity hidden by an invalid modular division.

## 2. Matrix systems and Smith-type reduction

For a linear system Ax=b over R_n, the relevant canonical tool is a Smith-type diagonal reduction over the finite chain ring R_n, using invertible row and column operations. If the diagonal form is:

U A V = diag(2^v1,...,2^vr,0,...,0),

with U,V invertible over R_n and 0 <= v_i < n, then after x=V z and b'=U b, each pivot equation is:

2^v_i z_i = b'_i (mod 2^n).

Solvability requires 2^v_i divides b'_i for each pivot and zero right-hand sides in the zero rows. The kernel cardinality is:

|ker A| = 2^(sum(v_i) + n(q-r)),

where q is the number of columns. This formula counts solutions in the homogeneous system; an inhomogeneous system, when solvable, has the same number of solutions.

The diagonalization routine is not included in R1. Its algorithm and invariants must be implemented and separately tested before any matrix-derived constraint is used in a SHA-256 solver.

## 3. Exact relation to the SHA-256 r=4 barrier

The existing r=4 structural audit identifies coefficient-2 terms in selected shift equations. For an equation of the form:

2x = c (mod 2^32),

the exact conclusions are:
- odd c: no solution;
- even c: exactly two solutions;
- the two solutions differ by 2^31.

The kernel is {0,2^31}; the image consists of even residues. The ambiguity concerns the most significant bit of x, not the least significant bit.

This may support a branching reconstruction in a method where the rest of the equation is compatible. It does not show that the full SHA-256 r=4 preimage problem reduces to a single such equation.

## 4. Important restriction: do not apply naive low-bit lifting to SHA-256

A generic Hensel-style lift from modulo 2^k to modulo 2^(k+1) is not automatically valid for SHA-256.

The Boolean functions act on individual bit positions and ROTR permutes bit positions cyclically. The low k output bits after a rotation can depend on input bits outside the low-k residue class. Therefore reducing every 32-bit word modulo 2^k does not generally commute with the SHA-256 rotation and Boolean operations.

R1 permits 2-adic valuation and Smith-type reduction only for explicitly isolated linear/affine subproblems whose coefficient equations have been derived exactly. It does not permit treating the whole SHA-256 round function as a polynomial map over a 2-adic filtration without a separate proof.

For exact Boolean modeling, F_2 gate equations and carry variables can represent bit operations, but this is a different representation. Replacing the SHA-256 word ring by an odd-prime field F_p would not preserve the exact modulo-2^32 semantics.

## 5. R1 implementation boundary

- two_adic_linear.py implements exact scalar congruence solving and solution-count reporting over Z/(2^n Z).
- test_two_adic_linear.py exhaustively compares the scalar routine with brute force for small n and checks the 32-bit coefficient-2 kernel.
- Matrix Smith reduction, nonlinear SHA round lifting, and any solver pruning remain unimplemented.
- No solver constraint may be derived from an observed pattern alone. Any future constraint needs a separately stated and verified mathematical lemma before it is applied to reduce a search domain.

## 6. Non-claims

- No new theorem about full SHA-256 compression injectivity.
- No generic Hensel lifting result for SHA-256.
- No use of arbitrary odd-prime modular arithmetic as a substitute for 32-bit SHA-256 operations.
- No solver search-space reduction until the exact constraint is proved and regression-tested.
- No independent mathematical review is claimed.


## 7. Scalar implementation and CI evidence — 2026-12-14

- Implementation: 04_IMPLEMENTATIONS/Python/two_adic_linear.py.
- Tests: 05_VALIDATION/test_two_adic_linear.py.
- GitHub Actions preflight run: #49190652514; the combined reduced-residual and scalar 2-adic test command completed 12/12 PASS.
- Tested scalar rule includes the modulo-2^32 coefficient-2 cases: even right-hand side has exactly two solutions differing by 2^31; odd right-hand side has no solution.
- The diagonal-system helper consumes a supplied Smith-diagonal form; it is not a general Smith normal form implementation.
- No SHA-256 solver pruning is derived from these tests. The full SHA-256 Boolean/rotation function is not treated as a naive 2-adic lift.

