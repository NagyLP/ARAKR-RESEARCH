# CL-007 T1–T5 Mathematical Re-Derivation — Elsőtiszt R1

**Record ID:** ARAKR-CL007-XO-REREDERIVATION-R1  
**Date:** 2026-12-13 (Europe/Budapest)  
**Reviewer:** Elsőtiszt (internal mathematical re-derivation)  
**Classification:** DERIVATION / INTERNAL_REVIEW  
**Independence boundary:** Re-derived from the SHA-256 round transition equations and checked against the repository's stated formulae. This is not a third-party review, not an external certification and not an independent execution environment.  
**Status:** NO ALGEBRAIC COUNTEREXAMPLE FOUND IN T1–T5; INDEPENDENT EXTERNAL REVIEW STILL PENDING.

## 1. Scope and common assumptions

Let R = Z/(2^32 Z). The initial chaining state is H=(a,b,c,d,e,f,g,h) in R^8. The message-schedule words W_t and round constants K_t are fixed. P_r is the working-state permutation after r SHA-256 rounds, without feed-forward, and C_r(H)=H+P_r(H), coordinate-wise in R.

The SHA-256 round transition is:

- T1 = h + Sigma1(e) + Ch(e,f,g) + K_t + W_t
- T2 = Sigma0(a) + Maj(a,b,c)
- (a',b',c',d',e',f',g',h') = (T1+T2,a,b,c,d+T1,e,f,g)

All additions/subtractions below are modulo 2^32. Rotations, XOR, Choose and Majority have their standard SHA-256 definitions.

## 2. T1 — Count of unit-coefficient shift equations

Use zero-based indices for H[0]..H[7], while C2..C8 denote the corresponding one-based output labels. After r rounds, the shifted coordinates remain original input words exactly while the shift has not left its four-word half:

| Feed-forward output | Working-state partner | Validity condition |
|---|---|---|
| C2 | H[1-r] | 0 <= 1-r <= 3 |
| C3 | H[2-r] | 0 <= 2-r <= 3 |
| C4 | H[3-r] | 0 <= 3-r <= 3 |
| C6 | H[5-r] | 4 <= 5-r <= 7 |
| C7 | H[6-r] | 4 <= 6-r <= 7 |
| C8 | H[7-r] | 4 <= 7-r <= 7 |

These are precisely the pure shift-plus-add output equations; C1 and C5 do not enter this list because their working-state coordinate contains a round T1/T2 expression. Counting the valid partners gives:

- r=1: C2,C3,C4,C6,C7,C8 (6 equations).
- r=2: C3,C4,C7,C8 (4 equations).
- r=3: C4,C8 (2 equations).
- r>=4: none.

Therefore L(r)=2*max(0,4-r). The derivation is algebraic and does not rely on sampling. The index convention above removes the possible ambiguity between zero-based word indices and one-based C labels.

**Finding:** T1 is supported under the fixed-round, fixed-W/K model.

## 3. T2 — Exact reconstruction cascades

The reconstructed state satisfies the last 8-r feed-forward output equations by construction. The remaining first r discrepancies form G_r. The identities below explain the reconstruction and make explicit what is, and is not, proved.

### 3.1 r=1

From C2=b+a, C3=c+b, C4=d+c, C6=f+e, C7=g+f and C8=h+g:

- D=C4-C3+C2=d+a.
- E=C8-C7+C6=h+e.
- f=C6-e; g=C7-C6+e; h=E-e.
- T1_0=h+Sigma1(e)+Ch(e,f,g)+K0+W0.
- Since C5=e+(d+T1_0) and d=D-a, a=e+D+T1_0-C5.
- Then b=C2-a, c=C3-C2+a, d=D-a.

Substitution gives C2..C8 exactly. C1 is the one residual condition.

### 3.2 r=2

Set g=C7-e and h=C8-f. Let:

- T1_0=h+Sigma1(e)+Ch(e,f,g)+K0+W0.
- d=C6-f-T1_0, because after two rounds the sixth working word is d+T1_0.
- b=C4-d.
- u=d+T1_0, the first-round working e-word used by round 1.
- T1_1=g+Sigma1(u)+Ch(u,e,f)+K1+W1.
- c=C5-e-T1_1, because the fifth working word after two rounds is c+T1_1.
- a=C3-c.

Substitution gives C3..C8 exactly. C1 and C2 are the two residual conditions.

### 3.3 r=3

Set h=C8-e. Define:

- T1_0=h+Sigma1(e)+Ch(e,f,g)+K0+W0.
- d=C7-g-T1_0, since the seventh working word after three rounds is d+T1_0.
- a=C4-d.
- u=d+T1_0.
- T1_1=g+Sigma1(u)+Ch(u,e,f)+K1+W1.
- c=C6-f-T1_1, since the sixth working word after three rounds is c+T1_1.
- v=c+T1_1.
- T1_2=f+Sigma1(v)+Ch(v,u,e)+K2+W2.
- b=C5-e-T1_2, since the fifth working word after three rounds is b+T1_2.

Substitution gives C4..C8 exactly. C1,C2,C3 are the three residual conditions.

### 3.4 Residual-map interpretation

For target C and free tuple x in R^r, let H_C(x) be the reconstructed state. Define G_r(x) as the first r coordinates of C_r(H_C(x))-C. The elimination identities establish:

`G_r(x)=0` if and only if all eight output coordinates match C.

This means each x yields one candidate preimage. It does not mean the candidate is a preimage for arbitrary x. It also does not establish a collision. For a fixed target C, two distinct preimages require x!=y and G_r(x)=G_r(y)=0.

The parameter domain has exactly 2^(32r) possible tuples. The 96-bit r=3 domain does not by itself establish a 2^48 practical runtime or guarantee a collision; 2^48 is only a birthday-scale heuristic under random-like-map assumptions.

**Finding:** T2 is supported as an exact parametrization and residual reduction for r=1,2,3. Reconstruction tests verify identities on tested inputs; they do not prove existence of a second zero of G_r.

## 4. T3 — Collision-difference additive subgroup

Suppose C_r(H1)=C_r(H2), and define Delta=H2-H1. For any output coordinate having the pure form C_m(H)=H_i+H_j, equality gives Delta_i+Delta_j=0, so Delta_i=-Delta_j in R.

Applying this to the positions from T1:

- r=1: C2,C3,C4 give (Delta0,Delta1,Delta2,Delta3)=(d,-d,d,-d); C6,C7,C8 give (Delta4,Delta5,Delta6,Delta7)=(e,-e,e,-e).
- r=2: C3,C4 give Delta2=-Delta0 and Delta3=-Delta1; C7,C8 give Delta6=-Delta4 and Delta7=-Delta5.
- r=3: C4 gives Delta3=-Delta0; C8 gives Delta7=-Delta4.

Thus the necessary differences are:

- r=1: (d,-d,d,-d,e,-e,e,-e).
- r=2: (a,b,-a,-b,e,f,-e,-f).
- r=3: (a,b,c,-a,e,f,g,-e).

These sets are additive subgroups of R^8, not vector subspaces over F2. For r<=3 the parameterization is one-to-one because the free coordinates appear unchanged in Delta, so the subgroup cardinality is 2^(64r). This is a count of allowed necessary differences, not a count of actual collisions.

For r>=4, T1 supplies no pure shift equations of this form. That means this particular derivation gives no pairwise restrictions; it does not mean that every vector is realized by a collision.

**Finding:** T3 is a necessary condition, not a sufficient condition. It is suitable for restricting a sound r<=3 search, but only if both its derivation and the encoded differential equation are correct.

## 5. T4 — Unique fixed point

Every individual fixed-W/K SHA-256 working-state round is bijective. Given its output (a',b',c',d',e',f',g',h'), recover:

- a=b', b=c', c=d', e=f', f=g', g=h'.
- T2=Sigma0(a)+Maj(a,b,c).
- T1=a'-T2.
- d=e'-T1.
- h=T1-Sigma1(e)-Ch(e,f,g)-K_t-W_t.

Every prior word is uniquely determined, so each round has an inverse. P_r, as a composition of these rounds, is bijective. Therefore exactly one H*=P_r^(-1)(0) satisfies P_r(H*)=0. For this state C_r(H*)=H*.

This proves exactly one fixed point for each fixed schedule and each r in the supported round range, including 64. It says nothing about whether two non-fixed states can share an output. A unique fixed point is not an injectivity theorem.

**Finding:** T4 is proved under the stated fixed-W/K assumptions.

## 6. T5 — r=4 coefficient-2 barrier

At four rounds, the eighth compression output is:

`C8 = 2h + d + Sigma1(e) + Ch(e,f,g) + K0 + W0`.

The fifth compression output is:

`C5 = 2e + a + Sigma1(e3) + Ch(e3,f3,g3) + K3 + W3`,

where e3,f3,g3 are the corresponding working-state words after the first three rounds. These follow from the four-round state rotation and feed-forward.

In R, the map x -> 2x has kernel {0,2^31} and image consisting of the even residues. Therefore a direct modular division by 2 is not uniquely invertible: an odd right-hand side has no solution, and an even right-hand side has two solutions. The high input bit is annihilated.

This blocks the specified unit-coefficient elimination step that would attempt to solve the doubled variable from this equation alone. It does not prove that the coupled system cannot be solved using other equations, nonlinear constraints, case splits or a different elimination strategy.

**Finding:** T5 is correct as a method-specific obstruction only.

## 7. Summary and unresolved gates

| Item | Re-derivation finding | Remaining limitation |
|---|---|---|
| T1 | Supported by shift indices | External independent review pending |
| T2 | Reconstruction identities algebraically consistent | Need distinct-zero search for r=3; reconstruction audits are not collision searches |
| T3 | Necessary additive subgroup derived | Not sufficient; external proof review pending |
| T4 | Proven under fixed-W/K assumptions | Does not imply injectivity |
| T5 | Exact coefficient-2 identities | Method-specific only |

No algebraic counterexample to T1-T5 was found in this re-derivation. This does not upgrade the repository's independent-review status: the author is Elsőtiszt, not an external reviewer; no independent third-party execution transcript is supplied. The r=3 solver experiment and 64-round two-state query are separate execution gates. CL-007 remains OPEN_NOT_PROVEN.
