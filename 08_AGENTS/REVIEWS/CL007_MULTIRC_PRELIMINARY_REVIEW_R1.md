# CL-007 Multi-Round Preliminary Mathematical Review R1

**Document ID:** ARAKR-CL007-REVIEW-R1  
**Review date in supplied source:** 2026-12-10  
**Source:** User-supplied file “3 körös 2(1).txt”  
**Review type:** Mathematical and implementation audit  
**Review status:** PRELIMINARY — NOT INDEPENDENTLY CERTIFIED  
**Scope:** T1–T5, r=1,2,3 elimination equations, fixed-point theorem and four-round coefficient-2 barrier.

> This is a preliminary review note supplied for archival and follow-up. No reviewer identity, separate execution environment, or independent execution transcript is supplied in the source. It must not be represented as a completed independent certification.

## 1. Executive findings

| Theorem | Preliminary finding | Required action |
|---|---|---|
| T1 | Algebraically consistent | Formalize indexing |
| T2 | Elimination formulas consistent | Publish substitution identities |
| T3 | Structural constraints supported | Use additive-subgroup terminology |
| T4 | Complete mathematical proof under fixed-schedule assumptions | Preserve notation and assumptions |
| T5 | Exact coefficient identities | Clarify method-specific scope |

The supplied derivations have a coherent algebraic structure. Manual reconstruction of the first three elimination cascades confirms that the formulas are consistent with SHA-256 state rotation and feed-forward equations. A separate executable substitution test remains necessary.

## 2. T1 — Shift-linear output count

Let the working state after round r be:

P_r(H) = (a_r,b_r,c_r,d_r,e_r,f_r,g_r,h_r).

The SHA-256 state rotation gives:

- b_r = a_(r-1), c_r = b_(r-1), d_r = c_(r-1);
- f_r = e_(r-1), g_r = f_(r-1), h_r = g_(r-1).

The feed-forward equations are C_i = H_i + (P_r(H))_i.

The original input word remains in a shifted output coordinate until its shifted index leaves the corresponding four-word half. The valid unit-coefficient relations are:

| Output | Shifted input partner |
|---|---|
| C2 | H_(1-r) |
| C3 | H_(2-r) |
| C4 | H_(3-r) |
| C6 | H_(5-r) |
| C7 | H_(6-r) |
| C8 | H_(7-r) |

Only indices that remain within their respective four-word halves are valid. Therefore:

L(r) = 2(4-r) for 1<=r<=3, and L(r)=0 for r>=4.

Preliminary finding: T1 is algebraically supported.

## 3. T2 — Explicit elimination verification

The three reconstruction procedures can be checked by substituting the reconstructed variables into the original feed-forward equations. All operations are modulo 2^32.

### Round 1

Free variable: e.

The six directly available relationships determine:

- f = C6 - e
- g = C7 - C6 + e
- h = C8 - C7 + C6 - e

Define:

- D = C4 - C3 + C2
- E = C8 - C7 + C6
- T1 = h + Sigma1(e) + Ch(e,f,g) + K0 + W0

Then:

- a = e + D + T1 - C5
- b = C2 - a
- c = C3 - C2 + a
- d = D - a

This determines all eight input words from e and the target output C.

### Round 2

Free variables: e,f.

First:

- g = C7 - e
- h = C8 - f
- T1 = h + Sigma1(e) + Ch(e,f,g) + K0 + W0
- d = C6 - f - T1
- b = C4 - d
- u = d + T1
- T1' = g + Sigma1(u) + Ch(u,e,f) + K1 + W1

Then:

- c = C5 - e - T1'
- a = C3 - c

Thus all eight input words are determined by e,f.

### Round 3

Free variables: e,f,g.

First:

- h = C8 - e
- T1 = h + Sigma1(e) + Ch(e,f,g) + K0 + W0
- d = C7 - g - T1
- a = C4 - d
- u = d + T1
- T1' = g + Sigma1(u) + Ch(u,e,f) + K1 + W1
- c = C6 - f - T1'
- v = c + T1'
- T1'' = f + Sigma1(v) + Ch(v,u,e) + K2 + W2
- b = C5 - e - T1''

This reproduces the supplied elim3 implementation.

Preliminary finding: the three elimination formulas are algebraically consistent with the round equations. A full independent executable substitution test remains a separate acceptance requirement.

## 4. T3 — Terminological correction

For a collision, the shift-linear equations impose relations of the form:

Delta_i = -Delta_j (mod 2^32).

The resulting sets are additive subgroups of:

(Z/(2^32 Z))^8.

They should not be described as vector subspaces over F2. The corrected terminology is:

**Collision-difference additive subgroup with 2r free 32-bit coordinates.**

Its cardinality is:

2^(32 * min(8,2r)).

The alternating-sign patterns in the structural theorem remain:

- r=1: (d,-d,d,-d,e,-e,e,-e)
- r=2: (a,b,-a,-b,e,f,-e,-f)
- r=3: (a,b,c,-a,e,f,g,-e)

The patterns follow from the corresponding shift-linear equations. The review source reports checking the r=1 and r=2 patterns against the published counterexamples.

## 5. T4 — Unique fixed-point theorem

For a fixed schedule, every individual SHA-256 round is invertible. Given the post-round state, the inverse reconstructs:

- T2 = Sigma0(b) + Maj(b,c,d)
- T1 = a' - T2
- h = T1 - Sigma1(e) - Ch(e,f,g) - K_t - W_t

The remaining previous state words follow from state rotation and modular subtraction.

Thus P_r is bijective as a composition of round bijections. There exists exactly one:

H* = P_r^(-1)(0)

and therefore C_r(H*) = H*.

This theorem does not depend on the round count. It does not imply that C_r is injective.

Preliminary finding: T4 is mathematically established under the fixed-schedule assumptions.

## 6. T5 — Four-round coefficient-2 barrier

At four rounds:

C8 = h + (d + T1).

Substituting the first-round expression for T1 gives:

C8 = 2h + d + Sigma1(e) + Ch(e,f,g) + K0 + W0.

Similarly:

C5 = e + (a + e + Sigma1(e3) + Ch(e3,f3,g3) + K3 + W3)

so:

C5 = 2e + a + Sigma1(e3) + Ch(e3,f3,g3) + K3 + W3.

Since multiplication by 2 is not invertible in Z/(2^32 Z), these equations cannot be inverted for the doubled variable by direct modular division.

**Scope qualification:** non-invertibility of multiplication by two does not prove that the entire coupled equation system has no alternative elimination method.

Preliminary finding: T5 is correct as a method-specific obstruction.

## 7. Complexity interpretation

For an r-word residual mapping, the domain has N = 2^(32r) possible inputs. A birthday-style collision search has the heuristic scale sqrt(N) = 2^(16r):

| Rounds | Heuristic birthday scale |
|---|---:|
| 1 | 2^16 |
| 2 | 2^32 |
| 3 | 2^48 |

This estimate assumes collision-like behavior of the residual mapping. It is not a guaranteed collision bound and does not establish that the residual mapping is non-injective.

No wall-clock estimate follows from this heuristic without a measured throughput, reproducible environment, collision-detection overhead and archived run record.

## 8. Required amendments

Before publishing the next revision:

1. Replace T3's unqualified “linear subspace” terminology with “additive subgroup”.
2. Include explicit substitution identities for elim1, elim2 and elim3.
3. Clarify that T5 excludes direct unit-coefficient elimination, not every possible elimination method.
4. Describe birthday complexity as a heuristic estimate.
5. Keep CL-031 and CL-007 open.
6. Archive an independently reproduced test execution.
7. Keep reconstruction validation separate from a search for a second preimage.

## 9. Preliminary review verdict

| Item | Verdict |
|---|---|
| T1 | SUPPORTED |
| T2 | ALGEBRAICALLY CONSISTENT |
| T3 | SUPPORTED WITH TERMINOLOGY CORRECTION |
| T4 | PROVEN under fixed-schedule assumptions |
| T5 | SUPPORTED WITH SCOPE LIMITATION |
| CL-007 | OPEN_NOT_PROVEN |

Overall: PRELIMINARY MATHEMATICAL REVIEW — NO FULL-ROUND SECURITY CLAIM.

The current results support the reduced-round structural framework. They do not prove non-injectivity at three or more rounds. The full 64-round SHA-256 compression injectivity question remains unresolved.

