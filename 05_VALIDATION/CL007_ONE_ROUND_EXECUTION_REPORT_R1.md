# CL-007 One-Round Compression Injectivity — Execution Report R1

- **Report ID:** ARAKR-CL007-EXEC-R1
- **Date:** 2026-12-09 (Europe/Budapest)
- **Classification:** DERIVATION + EXECUTED_TEST
- **Environment:** Python 3.10.9, NumPy 2.2.6, pytest 7.4.4 (local sandbox)
- **Independent review:** NOT PERFORMED

## 1. Result

For fixed (W, K) the one-round compression map `C(H) = H + R_{W,K}(H)` is **NOT injective**
on (Z/2^32)^8. A counterexample was constructed and verified with the REAL SHA-256
first-round constants `K0 = 0x428a2f98` and `W0 = 0x61626380` (first schedule word of the
"abc" message block):

```
H1 = 9c498815 dfa4bd0d a046e6c3 6ba3134b 00000e74 dc1e490a 00995c7f eecda2c8
H2 = 64faba8a 16f38a98 68f81938 a2f1e0d6 00012c9d dc1d2ae1 009a7aa8 eecc849f
C  = ec07d275 7bee4522 7feba3d0 0be9fa0e 1d7de9e2 dc1e577e dcb7a589 ef66ff47
```

`C(H1) = C(H2) = C` and `H1 != H2`, both checked by direct forward computation.

## 2. Structural lemma (DERIVATION)

Equality of the shift outputs `C2 = a+b`, `C3 = b+c`, `C4 = c+d` forces
`db = -da`, `dc = da`, `dd = -da`; equality of `C6 = f+e`, `C7 = g+f`, `C8 = h+g` forces
`df = -de`, `dg = de`, `dh = -de`. Hence word-wise mod 2^32:

```
H1 - H2 = (delta, -delta, delta, -delta, eps, -eps, eps, -eps)
```

Observed on the counterexample: `delta = 374ecd8b`, `-delta = c8b13275`,
`eps = fffee1d7`, `-eps = 00011e29`. The collision search space is therefore a
two-parameter family, not the full 2^256.

## 3. One-round reduction (DERIVATION, verified)

With `D = C4-C3+C2` and `E = C8-C7+C6`, every word is determined by `e` alone:

```
f = C6-e, g = C7-C6+e, h = E-e
T1(e) = h + Sigma1(e) + Ch(e,f,g) + K + W
a = e + D + T1(e) - C5,  b = C2-a,  c = C3-C2+a,  d = D-a
F(e) = e + 2*T1(e) + T2(a(e))   must equal   C1 + C5 - D
```

Verified exactly on 20000 random states and 3 edge states (all-zero, all-ones, mixed).

## 4. Search method and cost

Any duplicate value of `F` yields two preimages of one output (only `C1` is adjusted).
A birthday search over `n = 2^18` values of `e` produced **8 colliding pairs**, matching
the heuristic expectation `n^2 / 2^33 = 8`. Runtime 0.03 s. A full 2^32 sweep was measured
at 12.31 M evaluations/s (ETA ~349 s) and was NOT needed.

## 5. Exploratory toy analogue (NOT SHA-256)

A 16-bit structural analogue with re-defined rotation constants gave solution-count
histogram `{1:20, 2:24, 3:12, 4:4}` over 60 targets. This is heuristic only and is
never transferred as evidence about SHA-256.

## 6. Binding limits

1. ONE round with fixed (W,K). **CL-007 (64-round compression) remains OPEN_NOT_PROVEN.**
2. This is NOT a SHA-256 collision, NOT a preimage, NOT a security break. CL-015 unchanged.
3. The round map R remains bijective (CL-004, CL-005 untouched); only the feed-forward
   sum fails injectivity.
4. Consequence: the inference "P bijective implies x+P(x) bijective" fails concretely
   inside SHA-256's own round structure, not only in the abstract P(x) = -x example.

## 7. Reproduction

```
PYTHONPATH=04_IMPLEMENTATIONS/Python python -m pytest -q 05_VALIDATION/test_cl007_one_round_probe.py
PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/cl007_one_round_probe.py
```

Observed: 12 passed; CLI exit 0; "published counterexample verifies: True".

## 8. Next gates

- Independent mathematical review of Sections 2-3.
- Two-round extension: the reduction no longer collapses to one unknown; a new
  derivation is required before any search is attempted.
- CL-007 must NOT be flipped on the basis of this one-round result.

- 
