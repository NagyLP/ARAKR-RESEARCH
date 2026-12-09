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

## T3 — Collision-difference subspace

For any collision, `Delta = H1 - H2` lies in a linear subspace of
`32 * min(8, 2*r)` bits, with an alternating sign pattern:

- r=1: `(d,-d,d,-d, e,-e,e,-e)` — 2 free words
- r=2: `(a,b,-a,-b, e,f,-e,-f)` — 4 free words
- r=3: `(a,b,c,-a, e,f,g,-e)` — 6 free words
- r>=4: unconstrained — 8 words

**Proof.** Each shift-linear equation `C_m = H_m + H_j` forces `Delta_m = -Delta_j`.
Chaining these relations across each half leaves `2r` free words for r <= 3. QED.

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

Executed 200/200 for both identities. Since 2 is not invertible modulo 2^32, the low
bit of that unknown is lost, so no explicit unit-coefficient elimination exists.

**Scope of the barrier:** it excludes THIS elimination method at r >= 4. It is not a
security argument and does not exclude differential, meet-in-the-middle or SAT approaches.

## Complexity ladder

| r | residual | birthday work | status |
|---|---|---|---|
| 1 | 32 bit | 2^16 | counterexample published |
| 2 | 64 bit | 2^32 | counterexample published |
| 3 | 96 bit | 2^48 | not attempted; ESTIMATE ~49 days at measured throughput |
| >=4 | 256 bit | 2^128 | generic; structural barrier |

The r=3 to r=4 transition multiplies the work by 2^80. This is a structural break, not a
gradual degradation.

## Binding non-claims

1. No non-injectivity is proven for r >= 3. Two counterexamples do not lift to higher
   round counts: `P_r` is bijective and short-round collisions do not propagate.
2. CL-007 (64-round compression bijectivity in the chaining state) remains OPEN_NOT_PROVEN.
3. CL-015 (arbitrary SHA-256d preimage recovery) remains OPEN.
4. All statements are free-start: arbitrary chaining values with fixed (W_i, K_i).
   They are NOT SHA-256 collisions, NOT preimages, NOT a security break.
5. The ~49-day figure is an ESTIMATE extrapolated from a measured rate; it is
   hardware-dependent and excludes collision-detection memory overhead.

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

