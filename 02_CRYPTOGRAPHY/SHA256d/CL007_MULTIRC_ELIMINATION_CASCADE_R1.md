# CL-007 Explicit Elimination Cascade R1

**Document ID:** ARAKR-CL007-ELIMINATION-R1  
**Date:** 2026-12-13 (Europe/Budapest)  
**Baseline:** master a1ac9bc4a80b26d393ce0bd4cd06fb3cb8ef2c7c  
**Classification:** DERIVATION + IMPLEMENTATION + EXECUTED_TEST  
**Review status:** INDEPENDENT_REVIEW_PENDING  
**Scope:** Free-start SHA-256 compression, fixed message schedule and constants, arithmetic modulo 2^32.

## 1. Research objective

For r = 1, 2, 3, reconstruct a candidate eight-word chaining state H from:

- a target compression output C = C_r(H);
- the fixed message schedule W and SHA-256 constants K;
- r free 32-bit words.

The free words are e for r=1, (e,f) for r=2, and (e,f,g) for r=3.

This is an explicit parametrization of candidate preimages. It is not, by itself, a collision search.

## 2. Elimination identities

All operations below are in Z/(2^32 Z). C1..C8 and H=(a,b,c,d,e,f,g,h) use one-based output labels and the usual SHA-256 state-word order.

Let:

T1_0 = h + Sigma1(e) + Ch(e,f,g) + K0 + W0.

### r = 1 — one free word e

The directly available shift equations yield:

- D = C4 - C3 + C2
- E = C8 - C7 + C6
- f = C6 - e
- g = C7 - C6 + e
- h = E - e

Then compute T1_0 and reconstruct:

- a = e + D + T1_0 - C5
- b = C2 - a
- c = C3 - C2 + a
- d = D - a

The resulting H satisfies output equations C2..C8. The only remaining output condition is C1.

### r = 2 — two free words e,f

First:

- g = C7 - e
- h = C8 - f
- T1_0 = h + Sigma1(e) + Ch(e,f,g) + K0 + W0
- d = C6 - f - T1_0
- b = C4 - d
- u = d + T1_0
- T1_1 = g + Sigma1(u) + Ch(u,e,f) + K1 + W1

Then:

- c = C5 - e - T1_1
- a = C3 - c

The resulting H satisfies output equations C3..C8. The remaining conditions are C1 and C2.

### r = 3 — three free words e,f,g

First:

- h = C8 - e
- T1_0 = h + Sigma1(e) + Ch(e,f,g) + K0 + W0
- d = C7 - g - T1_0
- a = C4 - d
- u = d + T1_0
- T1_1 = g + Sigma1(u) + Ch(u,e,f) + K1 + W1
- c = C6 - f - T1_1
- v = c + T1_1
- T1_2 = f + Sigma1(v) + Ch(v,u,e) + K2 + W2

Finally:

- b = C5 - e - T1_2

The resulting H satisfies output equations C4..C8. The remaining conditions are C1, C2 and C3.

These formulae are the identities implemented by elim1(), elim2() and elim3() in cl007_multirc_probe.py. The new cl007_elimination.py module supplies the common reconstruction, residual and full-output verification interface.

## 3. Reduced residual map

For a fixed target C and free-word tuple x, let H_C(x) be the reconstructed state.

Define:

G_r(x) = ( C_r(H_C(x))[i] - C[i] ) for i = 0,...,r-1.

Thus:

G_r : (Z/(2^32 Z))^r -> (Z/(2^32 Z))^r.

The remaining 8-r output coordinates are satisfied by the elimination identities. Therefore:

G_r(x) = 0  iff  C_r(H_C(x)) = C

where the equality on the right checks all eight output words.

This is an exact equivalence for the implemented reconstruction map, modulo 2^32. The residual is not a hash digest and does not change the free-start scope.

### Collision condition — critical distinction

For a fixed target C, a collision requires two distinct free tuples x != y such that:

G_r(x) = 0 and G_r(y) = 0.

A test that starts with a known H, computes C=C_r(H), and reconstructs H using its original free words verifies the reconstruction identity for that known preimage. It does not show that a second zero of G_r exists.

Accordingly:

- r=1 and r=2 retain their separately verified collision counterexamples.
- r=3 reconstruction is implemented and tested here.
- r=3 non-injectivity remains OPEN; no three-round collision is asserted.
- CL-031 and full 64-round CL-007 remain open.

## 4. Implementation and validation

Implementation:

- 04_IMPLEMENTATIONS/Python/cl007_elimination.py
- Dependency: 04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py

Validation:

- 05_VALIDATION/test_cl007_elimination_verification.py
- 200 deterministic random states at each r=1,2,3;
- six structured/edge states, checked at all three round depths;
- all eight reconstructed input words compared;
- all eight compression output words checked;
- arbitrary target outputs and arbitrary free words used to verify the eliminated 8-r output equations;
- residual compared against the exact first-r output discrepancies;
- zero residual checked as equivalent to full eight-word preimage verification;
- modulo-2^32 input normalization checked;
- forward/inverse round-trip tested for r=1,2,3,4,8,64, in both composition orders.

Reproduction commands:

    PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_elimination.py --samples 200

    PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest -v 05_VALIDATION.test_cl007_elimination_verification

The existing Python workflow discovers this unittest module with its standard-library test discovery step; no workflow modification is required.

GitHub Actions run #49042104414 executed source/test commit 3c70f65914f565bc143a8f7fe5e75832ac2d9e5f on a GitHub-hosted Ubuntu runner with Python 3.13.18. The unittest-discovery phase reported 113 tests in 0.702s, OK; all 12 tests in test_cl007_elimination_verification.py reported ok. The four explicit pytest groups passed. The same run generated the 192-record ISR01 trace and uploaded artifact #16645950969 (15,752 bytes; GitHub digest sha256:21c9ea4ab370aea544c91063f1bf2545e4278344ece6744a309000f86e126f44). CPU smoke run #49042104427 passed Linux/GCC and Windows/MSVC jobs.

The current branch head later received a documentation-only Classification-header correction at commit 263fb11d9c710fca5b409cd34dbae0efc9998be7; comparing 3c70f659..263fb11d shows only this one Markdown file changed. The implementation and validation source blobs tested by run #49042104414 are therefore unchanged at the current PR head. A fresh PR-triggered run is still required as the final merge gate.

Execution report: ../../05_VALIDATION/CL007_ELIMINATION_EXECUTION_REPORT_R1.md.

The local and GitHub Actions outputs, exact commit and environment must be archived before any EXECUTED_PASS status is assigned. Passing reconstruction tests do not constitute an independent symbolic proof.

## 5. CL register extension

The register additions are CL-032 through CL-039:

- CL-032: collision-difference sets are additive subgroups of (Z/(2^32 Z))^8, not vector subspaces over F2.
- CL-033: one-round eight-word reconstruction tests.
- CL-034: two-round eight-word reconstruction tests.
- CL-035: three-round eight-word reconstruction tests.
- CL-036: birthday estimates are generic square-root heuristics under a random-like mapping assumption.
- CL-037: forward/inverse working-state round trips for tested states through 64 rounds.
- CL-038: explicit r=1,2,3 elimination reconstruction implementation.
- CL-039: reduced residual maps G_r for r=1,2,3.

CL-032 and CL-036 are derivations with independent review pending. Test and implementation statuses must be updated only from archived execution evidence.

## 6. Terminology and mathematical scope

The collision-difference sets from the alternating constraints are additive subgroups of the ring module (Z/(2^32 Z))^8. They are not vector subspaces over F2: the additive group of Z/(2^32 Z) is not an F2-vector space.

For r<=3 the subgroup has 2r free 32-bit coordinates and cardinality:

2^(32 * 2r) = 2^(64r).

Equivalently, its log2-cardinality is 32 * min(8,2r) bits. For r>=4 these particular shift-linear equations impose no further pairing constraints; this does not prove that the full collision-difference set is unrestricted.

The birthday scales 2^16, 2^32 and 2^48 for 32-, 64- and 96-bit residual domains are generic square-root heuristics. They assume random-like residual-map behavior. They are not guaranteed collision bounds, not demonstrated attack complexities, and not proof that a zero or collision exists. No reproducible throughput artifact supporting a fixed elapsed-time estimate for 2^48 work is recorded here; therefore no wall-clock claim is made.

## 7. Review status and non-claims

A supplied preliminary review note is archived separately as:

08_AGENTS/REVIEWS/CL007_MULTIRC_PRELIMINARY_REVIEW_R1.md

It is explicitly marked PRELIMINARY — NOT INDEPENDENTLY CERTIFIED. It is not accepted as a completed independent review.

Binding limitations:

- Free-start chaining-state mapping only; fixed W and K.
- No SHA-256 digest collision or arbitrary digest preimage claim.
- No security break or practical attack claim.
- The r=4 coefficient-2 issue is a barrier for the specified unit-coefficient elimination method only.
- Reconstruction of a known preimage is not discovery of a second preimage.
- CL-031 remains OPEN; CL-007 remains OPEN_NOT_PROVEN.
