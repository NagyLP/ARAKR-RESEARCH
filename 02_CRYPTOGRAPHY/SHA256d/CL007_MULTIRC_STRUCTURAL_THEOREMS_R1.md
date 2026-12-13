# CL-007 Multi-Round Structural Theorems R1

- **Document ID:** ARAKR-CL007-MULTIRC-R1
- **Date:** 2026-12-09 (Europe/Budapest)
- **Classification:** DERIVATION + EXECUTED_TEST
- **Subject:** `C_r(H) = H + P_r(H)` word-wise mod 2^32, `P_r` = r SHA-256 rounds,
  fixed schedule.
- **Implementation:** `04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py` (stdlib only)
- **Tests:** `05_VALIDATION/test_cl007_multirc_probe.py` (unittest, 19 tests)
- **Independent review:** NOT PERFORMED

## 0. Evidence status of this record

The structural checks below were executed on 2026-12-09 with an independent
standard-library implementation, 200 sampled states per round depth, using the real
single-block "abc" schedule (`W0 = 61626380`, `W1 = 00000000`, `W15 = 00000018`).
The packaged module and its unittest suite in this PR reproduce the same formulas;
their first CI execution is pending at the time of writing. No test result is claimed
for the packaged files until that run is archived.

## T1 — Shift-linear output count

Exactly `L(r) = 2 * max(0, 4 - r)` of the eight output equations are affine with unit
coefficients (pure shift plus addition).

**Proof.** By the shift structure, `C_m = H_m + a_{r-k}` for m in {2,3,4} and
`C_m = H_m + e_{r-k}` for m in {6,7,8}. The shifted word is an ORIGINAL input word
exactly when its index is <= 0. This gives partner indices
`C2 -> 1-r`, `C3 -> 2-r`, `C4 -> 3-r`, `C6 -> 5-r`, `C7 -> 6-r`, `C8 -> 7-r`,
valid while they stay inside their half. Counting the valid ones yields 2*(4-r) for
r <= 3 and 0 afterwards. QED.

Executed, r = 1..8, 200 states each:

| r | linear C-positions | count | formula |
|---|---|---|---|
| 1 | 2,3,4,6,7,8 | 6 | 6 |
| 2 | 3,4,7,8 | 4 | 4 |
| 3 | 4,8 | 2 | 2 |
| 4..8 | none | 0 | 0 |

## T2 — Elimination cascade and residual dimension

For r in {1,2,3} the preimage problem reduces, after explicit expression of 8-r words,
to a residual map `G_r : (Z/2^32)^r -> (Z/2^32)^r`, i.e. 32*r bits. For r >= 4 no such
cascade exists (see T5).

Executed exact reconstruction: r=1 200/200, r=2 200/200, r=3 200/200.
Free words: r=1 `(e)`; r=2 `(e,f)`; r=3 `(e,f,g)`.

## T3 — Collision-difference additive subgroup

For any ordered collision pair `(H1,H2)`, define `Delta = H2 - H1` word-wise modulo
`2^32`, so `H2 = H1 + Delta`. Then `Delta` lies in an additive subgroup of the ring
module `(Z/(2^32 Z))^8`, with an alternating sign pattern. This orientation matches
`modular_difference(left,right)` in `cl007_differential.py` and the differential identity
used in the solver. Reversing the pair negates `Delta`; subgroup membership is unchanged
because the subgroup is closed under additive inverses. It is not a vector subspace over
F2: the additive group of `Z/(2^32 Z)` is not an F2-vector space.

For r<=3 the subgroup is isomorphic to `(Z/(2^32 Z))^(2*r)`: it has 2r free 32-bit
coordinates and cardinality `2^(32 * min(8, 2*r))`. Equivalently, its log2-cardinality is
`32 * min(8, 2*r)` bits. These are group-cardinality bits, not vector-space dimension bits.

- r=1: `(d,-d,d,-d, e,-e,e,-e)` — 2 free words
- r=2: `(a,b,-a,-b, e,f,-e,-f)` — 4 free words
- r=3: `(a,b,c,-a, e,f,g,-e)` — 6 free words
- r>=4: these shift-linear equations add no pairwise constraints — 8 free coordinates at this stage only; this does not assert that every difference is realized by a collision

**Proof.** Subtract the first state's output equation from the second. Each shift-linear
coordinate `C_m(H)=H_m+H_j` gives `Delta_m + Delta_j = 0`, hence
`Delta_m = -Delta_j`. Chaining these relations across each half leaves `2r` free words
for r <= 3. QED.

Verified on both published counterexamples.

## T4 — Unique fixed point (valid for EVERY r, including 64)

`P_r` is a bijection, so the zero state has exactly one preimage:

```
H* = P_r^{-1}(0)   =>   C_r(H*) = H* + 0 = H*
```

Hence `C_r` has exactly one fixed point for every round count and every fixed schedule.

Executed for r = 1, 2, 3, 4, 8, 64: `P_r(H*) = 0` and `C_r(H*) = H*` in all cases.

**A unique fixed point does NOT imply injectivity.** The r=1 and r=2 counterexamples
coexist with T4 without contradiction.

## T5 — The r=4 barrier

At r = 4 two output equations acquire an exact coefficient 2 on an unknown:

```
C8 = 2h + d + Sigma1(e) + Ch(e,f,g) + K0 + W0
C5 = 2e + a + Sigma1(e3) + Ch(e3,f3,g3) + K3 + W3
```

Executed 200/200 for both identities. Multiplication by 2 modulo 2^32 has kernel
`{0, 2^31}` and image consisting only of even residues. The most significant input bit
(bit 31), not the least significant bit, is annihilated. Therefore the doubled variable
cannot be recovered uniquely by direct modular division. This blocks the specified
unit-coefficient elimination step only.

**Scope of the barrier:** it excludes THIS elimination method at r >= 4. It is not a
security argument and does not exclude differential, meet-in-the-middle or SAT approaches.

## Complexity ladder

| r | residual | birthday work | status |
|---|---|---|---|
| 1 | 32 bit | 2^16 | counterexample published |
| 2 | 64 bit | 2^32 | counterexample published |
| 3 | 96 bit | 2^48 | not attempted; generic birthday heuristic only; no wall-clock estimate |
| >=4 | 256 bit | 2^128 | generic 256-bit birthday heuristic only; no cascade established |

The heuristic scales 2^48 and 2^128 differ by 2^80, but they describe different residual
domains and do not establish an actual attack cost or a proven discontinuity in collision
difficulty. No reproducible throughput artifact supporting a fixed elapsed-time estimate
for 2^48 work is archived.

## Binding non-claims

1. No non-injectivity is proven for r >= 3. Two counterexamples do not lift to higher
   round counts: `P_r` is bijective and short-round collisions do not propagate.
2. CL-007 (64-round compression bijectivity in the chaining state) remains OPEN_NOT_PROVEN.
3. CL-015 (arbitrary SHA-256d preimage recovery) remains OPEN.
4. All statements are free-start: arbitrary chaining values with fixed (W_i, K_i).
   They are NOT SHA-256 collisions, NOT preimages, NOT a security break.
5. No wall-clock estimate for the 2^48 r=3 heuristic is archived. The heuristic is not
   a demonstrated collision-search cost and does not establish that a collision exists.

## Reproduction

```
PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_multirc_probe.py --samples 200
PYTHONPATH=04_IMPLEMENTATIONS/Python python -m unittest -v 05_VALIDATION.test_cl007_multirc_probe
```

The existing CI `unittest discover` step executes the test module without any workflow
change.

## Acceptance gates

Independent mathematical review of T1-T5 is required before any claim is upgraded to
INDEPENDENTLY_VERIFIED. The counterexamples are checkable by any third party from the
published constants alone.



## R1 elimination addendum — 2026-12-13

The explicit r=1,2,3 reconstruction wrapper and reduced residual map are documented in
[CL007_MULTIRC_ELIMINATION_CASCADE_R1.md](CL007_MULTIRC_ELIMINATION_CASCADE_R1.md).
The wrapper is implemented in
[cl007_elimination.py](../../04_IMPLEMENTATIONS/Python/cl007_elimination.py), with
full-output tests in
[test_cl007_elimination_verification.py](../../05_VALIDATION/test_cl007_elimination_verification.py).

The validation distinction is mandatory: 200/200 reconstructions from known input states
verify the elimination identities, not the existence of a second preimage. A fixed target C
has a collision only if two distinct free tuples are both zeros of G_r. No r=3 collision
is claimed; CL-031 remains OPEN and full CL-007 remains OPEN_NOT_PROVEN.

T3 is an additive subgroup, not an F2 vector subspace. The r=4 coefficient-2 barrier is
method-specific; it does not rule out other elimination or cryptanalytic methods.
