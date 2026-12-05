# GI Candidate Coupled-Closure Proof Review — 2026-12-05

**Review ID:** ARAKR-GI-COUPLED-REVIEW-001  
**Reviewed artifact:** `01_GI_MATHEMATICS/GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`  
**Classification:** SEPARATE MATHEMATICAL RE-DERIVATION / CONDITIONAL REVIEW  
**Verdict:** ACCEPT the spectral-radius theorem under the stated candidate-closure assumptions; INCONCLUSIVE for the original GI model.

## 1. Review boundary

This review re-derives the matrix and proof cases from the candidate closure in the reviewed artifact. It is not a reconstruction of the raw original Branch, and it is not an external Copilot-agent report.

The candidate state is:

[
x_t=(E_t,I_t,D_t,L_t)^T
]

with the proposed updates:

[
egin{aligned}
E_{t+1}&=(1-arepsilon_1)E_t+arepsilon_1 L_t,\
I_{t+1}&=I_t+arepsilon_2(alpha E_t+eta I_t+delta D_t),\
D_{t+1}&=D_t+arepsilon_3 h L_t,\
L_{t+1}&=L_t+Delta t,O(alpha E_t+eta I_t+delta D_t).
end{aligned}
]

The last line is a forward-Euler discretization of the continuous Luck integral, not an authenticated original recurrence.

## 2. Matrix re-derivation

Collecting coefficients gives:

[
A=
egin{bmatrix}
1-arepsilon_1 & 0 & 0 & arepsilon_1\
arepsilon_2alpha & 1+arepsilon_2eta & arepsilon_2delta & 0\
0 & 0 & 1 & arepsilon_3 h\
Delta t Oalpha & Delta t Oeta & Delta t Odelta & 1
end{bmatrix}.
]

Under:

- (0<arepsilon_1le 1);
- (arepsilon_2,arepsilon_3,Delta t,O,h>0);
- (alpha,eta,deltage0);

every entry of (A) is non-negative. The upper bound (arepsilon_1le1) is needed for this non-negativity argument because (A_{11}=1-arepsilon_1).

## 3. Spectral-radius proof re-derived

For non-negative matrices, entrywise monotonicity of the spectral radius gives two useful facts:

1. (ho(A)ge a_{ii}) for each diagonal entry (a_{ii});
2. if (B) is a principal submatrix of (A), then (ho(A)geho(B)).

These follow by embedding the relevant diagonal/submatrix into a same-size non-negative matrix bounded entrywise by (A), and applying Perron-Frobenius monotonicity.

### Case A: (eta>0)

[
A_{II}=1+arepsilon_2eta>1.
]

Therefore:

[
ho(A)ge A_{II}>1.
]

This case is correct.

### Case B: (eta=0,;delta>0)

The principal submatrix indexed by (D,L) is:

[
B_{DL}=
egin{bmatrix}
1&arepsilon_3h\
Delta t Odelta&1
end{bmatrix}.
]

Its characteristic polynomial is:

[
p(lambda)=(lambda-1)^2-arepsilon_3hDelta t Odelta.
]

Its Perron eigenvalue is:

[
ho(B_{DL})=1+sqrt{arepsilon_3hDelta t Odelta}>1.
]

Since (B_{DL}) is a principal submatrix:

[
ho(A)geho(B_{DL})>1.
]

This case is correct.

### Case C: (eta=0,;delta=0,;alpha>0)

The E/L coordinates form a closed subsystem: the E and L rows depend only on E and L. The corresponding diagonal block is:

[
B_{EL}=
egin{bmatrix}
1-arepsilon_1&arepsilon_1\
Delta t Oalpha&1
end{bmatrix}.
]

Its characteristic polynomial is:

[
p(lambda)
=(lambda-(1-arepsilon_1))(lambda-1)
-arepsilon_1Delta t Oalpha.
]

At (lambda=1):

[
p(1)=-arepsilon_1Delta t Oalpha<0.
]

Because this monic quadratic tends to positive infinity as (lambda	o+infty), it has a real root strictly greater than 1. Reordering the coordinates makes the full matrix block triangular with this E/L block on the diagonal; therefore that root is an eigenvalue of the full matrix, and (ho(A)>1).

This case is correct. The phrase “invariant E/L subsystem” is better stated as “closed E/L subsystem”; it is the E/L equations that evolve independently of I and D in this special case, while I and D can be downstream recipients.

### Exhaustiveness

For (alpha,eta,deltage0) not all zero, exactly one of these branches applies:
- (eta>0);
- (eta=0,delta>0);
- (eta=delta=0,alpha>0).

Thus the three cases exhaust the stated non-trivial non-negative coefficient domain.

## 4. Numerical illustration independently recomputed

For:

[
arepsilon_1=0.5,quad
arepsilon_2=arepsilon_3=alpha=eta=delta=O=h=Delta t=1,
]

the matrix is:

[
A=
egin{bmatrix}
0.5&0&0&0.5\
0.1&1.1&0.1&0\
0&0&1&0.1\
1&1&1&1
end{bmatrix}
]

and numerical eigenvalue recomputation gives:

[
lambda(A)approx
{0,;1.67416574,;0.92583426,;1}.
]

Therefore (ho(A)approx1.67416574), consistent with the analytic result. This is a numerical check of the illustrative matrix, not empirical validation.

## 5. Counterexamples and assumptions that cannot be dropped

The theorem is conditional. Removing its sign or closure assumptions can invalidate the strict (ho(A)>1) conclusion.

### 5.1 (O=0)

Take (arepsilon_1=0.5), (arepsilon_2=arepsilon_3=0.1), (alpha=1), (eta=delta=0), (h=1), (Delta t=1), and (O=0). Then:

[
A=
egin{bmatrix}
0.5&0&0&0.5\
0.1&1&0&0\
0&0&1&0.1\
0&0&0&1
end{bmatrix}.
]

This matrix is upper/lower triangular after a suitable coordinate ordering, with eigenvalues (0.5,1,1,1). Hence (ho(A)=1), not greater than 1. The system is still not asymptotically stable because of neutral unit modes, but the strict instability theorem no longer applies.

### 5.2 Sign-changing / negative O

In the two-dimensional E/L subsystem with (arepsilon_1=0.5) and (Delta t,Oalpha=-0.1):

[
B=
egin{bmatrix}
0.5&0.5\
-0.1&1
end{bmatrix}.
]

Its eigenvalues are approximately (0.63819660) and (0.86180340), both inside the unit circle. This directly shows that the positive (O) sign is material to the Case C positive-feedback conclusion. Other full-system modes and couplings must still be analyzed separately.

### 5.3 Zero or negative H9

If (h=0), the D/L positive loop in Case B is removed; its submatrix becomes triangular with a repeated unit eigenvalue when (eta=0,alpha=0). If (h<0), the matrix is not non-negative and the Perron-Frobenius comparison used in Case B is unavailable. Neither case proves stability of the full system; it only invalidates that proof branch.

### 5.4 Negative beta and state-dependent inputs

If (eta<0), the I diagonal multiplier (1+arepsilon_2eta) may be contracting, neutral, or sign-alternating. The all-non-negative matrix premise fails if the coefficient (Delta t Oeta) is negative. A fresh signed-matrix analysis is required; one cannot reuse the Perron-Frobenius proof.

If (O_t) or (H9_t) depends on state, changes sign, has delay, or varies over time, the constant matrix (A) no longer describes the system. The model may require extra state variables, a non-autonomous matrix product, or a nonlinear Jacobian along a trajectory. No conclusion follows from this constant-matrix theorem alone.

## 6. Dimensional and time-grid audit

The candidate closure introduces explicit assumptions that must remain visible:

| Expression | Required consistency |
|---|---|
| (L_t-E_t) in the E update | L and E must use a common normalized scale/unit |
| (Delta t,O,R_{macro}) in the L update | Must have the units of L |
| (arepsilon_2 R_{macro}) in the I update | Must have the units of I |
| (arepsilon_3 L H9) in the D update | Must have the units of D |

The continuous integral (int R_{macro}(	au)O(	au),d	au) is not itself a discrete state update. The forward-Euler accumulator is one possible discretization; the original time step, evaluation convention, and units have not been sourced.

## 7. Verdict

| Claim | Verdict |
|---|---|
| Candidate state matrix A follows from the listed candidate equations | ACCEPT |
| A is non-negative under the stated parameter constraints | ACCEPT |
| Cases A, B and C establish (ho(A)>1) | ACCEPT, conditional |
| Cases A/B/C exhaust all non-zero non-negative ((alpha,eta,delta)) | ACCEPT |
| Numerical example eigenvalues | ACCEPT, illustrative only |
| The theorem proves instability of the original GI model | REJECT |
| The candidate closure is established as the original source model | REJECT |
| Transfer to state-dependent, delayed, or sign-changing O/H9 | INCONCLUSIVE; requires a new model and proof |

## 8. Required source recovery

A result about the original GI model still requires:
- the complete raw Branch equations and exact time indexing;
- operational definitions and domains for (O(t)) and H9;
- the full (gamma(t)) expression;
- explicit state units, normalization, and parameter dimensions;
- the continuous-to-discrete time convention for Luck;
- the relation between E/I/D and the discretionary-income / total-capital ratio.

**Bottom line:** the positive-feedback instability theorem is mathematically sound for the proposed non-negative linear closure. It is not a theorem about the original GI model. No original-model global stability verdict is made.
