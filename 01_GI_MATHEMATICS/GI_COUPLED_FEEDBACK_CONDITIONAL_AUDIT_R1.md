# GI Coupled Feedback — Conditional Stability Counterexample R1

**Experiment / audit ID:** ARAKR-GI-COUPLED-001  
**Source baseline:** MASTER-R1 (2026-12-04)  
**Classification:** THEORETICAL / CONDITIONAL DERIVATION  
**Status:** PROPOSED DISCRETE CLOSURE; not the original GI specification  
**Purpose:** Test whether the isolated-branch stability observations remain valid after coupling the supplied recurrences through the macro-resonance and accumulated Luck terms.

## 1. Why this audit is needed

The existing preliminary audit correctly analyzes isolated branches under prescribed inputs:
- E converges when Luck is a constant exogenous target and (0<\varepsilon_1<2).
- I grows linearly when (R_{macro}) is externally fixed and positive.
- D grows linearly when the product (Luck\cdot H9) is externally fixed and positive.

Those statements are conditional. In MASTER-R1, however, (R_{macro}) is itself defined from E, I, and D, and Luck is an integral of (R_{macro}O). Treating these quantities as independent constant inputs suppresses feedback loops. This note examines one explicit closure to expose that distinction.

## 2. Candidate discrete closure — proposed, not original

Let the state be:

[
x_t = [E_t, I_t, D_t, L_t]^T
]

where (L_t) is an accumulated-state representation of Luck. For this conditional analysis only, assume:
- (R_{macro,t}=\alpha E_t+\beta I_t+\delta D_t);
- (O_t=O>0) is constant;
- (H9_t=h>0) is constant;
- the integral is discretized by a forward-Euler accumulation with step (\Delta t>0);
- all variables are normalized to compatible dimensionless scales, or coefficients carry the required units;
- (\varepsilon_1,\varepsilon_2,\varepsilon_3>0).

The proposed state update is:

[
E_{t+1}=E_t+\varepsilon_1(L_t-E_t)
]

[
I_{t+1}=I_t+\varepsilon_2(\alpha E_t+\beta I_t+\delta D_t)
]

[
D_{t+1}=D_t+\varepsilon_3 h L_t
]

[
L_{t+1}=L_t+\Delta t\,O(\alpha E_t+\beta I_t+\delta D_t)
]

This is a candidate closure for falsification, not a reconstruction of missing (\gamma(t)), (H9), or the original time indexing.

## 3. Linear state matrix

The candidate system is (x_{t+1}=Ax_t), with:

[
A=
\begin{bmatrix}
1-\varepsilon_1 & 0 & 0 & \varepsilon_1\\
\varepsilon_2\alpha & 1+\varepsilon_2\beta & \varepsilon_2\delta & 0\\
0 & 0 & 1 & \varepsilon_3 h\\
\Delta t O\alpha & \Delta t O\beta & \Delta t O\delta & 1
\end{bmatrix}
]

For (0<\varepsilon_1\leq1), and non-negative (\alpha,\beta,\delta), all entries of A are non-negative.

## 4. Conditional instability result

Assume:
- (0<\varepsilon_1\leq1);
- (\varepsilon_2,\varepsilon_3,\Delta t,O,h>0);
- (\alpha,\beta,\delta\geq0);
- at least one of (\alpha,\beta,\delta) is strictly positive.

Then the non-negative matrix A has spectral radius (\rho(A)>1). Therefore the zero fixed point of this particular linear closure is not asymptotically stable.

### Case A — (\beta>0)

The I diagonal entry is:

[
A_{II}=1+\varepsilon_2\beta>1.
]

For a non-negative matrix, (\rho(A)\geq A_{II}). Thus (\rho(A)>1).

### Case B — (\beta=0), (\delta>0)

The principal submatrix on the D and L coordinates is:

[
B=
\begin{bmatrix}
1 & \varepsilon_3 h\\
\Delta t O\delta & 1
\end{bmatrix}
]

Its Perron eigenvalue is:

[
\lambda_+(B)=1+\sqrt{\varepsilon_3h\Delta t O\delta}>1.
]

Since A is non-negative and contains B as a principal submatrix, (\rho(A)\geq\rho(B)>1).

### Case C — (\beta=0), (\delta=0), (\alpha>0)

The E/L coordinates form a closed subsystem:

[
B=
\begin{bmatrix}
1-\varepsilon_1 & \varepsilon_1\\
\Delta t O\alpha & 1
\end{bmatrix}
]

Its characteristic polynomial evaluated at 1 is:

[
p(1)=-\varepsilon_1\Delta t O\alpha<0.
]

The polynomial tends to positive infinity as (\lambda\to+\infty), so it has a real root greater than 1. This root is an eigenvalue of the full block-triangular system, hence (\rho(A)>1).

These cases cover every non-trivial non-negative coefficient triple ((\alpha,\beta,\delta)) under the stated assumptions.

## 5. Numerical illustration — not empirical evidence

For the illustrative parameters:

[
\varepsilon_1=0.5,\quad
\varepsilon_2=0.1,\quad
\varepsilon_3=0.1,\quad
\alpha=\beta=\delta=O=h=\Delta t=1,
]

the matrix is:

[
A=
\begin{bmatrix}
0.5&0&0&0.5\\
0.1&1.1&0.1&0\\
0&0&1&0.1\\
1&1&1&1
\end{bmatrix}
]

A numerical eigenvalue calculation gives approximately:

[
\lambda(A)\approx\{0,\ 1.67416574,\ 0.92583426,\ 1\}
]

and:

[
\rho(A)\approx1.67416574>1.
]

This is an illustrative calculation for the proposed closure only. It is not a fitted parameter set and not evidence about real economic observations.

## 6. Interpretation and limits

1. The isolated I-branch linear-growth test does not characterize the endogenous (R_{macro}) feedback. If (\beta>0), the candidate coupled recurrence contains the multiplicative factor (1+\varepsilon_2\beta).
2. The accumulated Luck state can close positive feedback loops through E, I, and D.
3. Under the explicit positive-parameter assumptions above, this candidate closure is unstable regardless of which one of (\alpha,\beta,\delta) supplies the non-zero macro coupling.
4. This does **not** prove that the original GI system is unstable. The original model does not specify the discrete Luck update, the complete (H9) definition, the sign/range of coefficients, or all time dependencies.
5. The result identifies a design requirement: any stabilized successor model must explicitly specify damping, saturation, bounded accumulation, sign constraints, or another mechanism that breaks the positive feedback. These are candidate interventions, not original GI equations.

## 7. Required independent review

The GI Dynamics Mathematician profile should independently verify:
- the state closure and matrix derivation;
- the Perron-Frobenius comparison used in Cases A and B;
- the invariant E/L subsystem and root argument in Case C;
- whether any hidden dimensional or time-discretization assumption invalidates the proposed closure;
- counterexamples under negative, zero, delayed, or state-dependent (O) and (H9);
- which minimal additional source definitions are required before the result can be transferred to the original GI model.

## 8. Evidence labels

- MASTER-R1 equations: SOURCE_FACT from the Kapitány-provided handover.
- Candidate discrete Luck update: PROPOSED_ARCHITECTURE.
- Matrix A: DERIVATION conditional on Section 2 assumptions.
- Spectral-radius conclusion: DERIVATION conditional on Section 4 assumptions.
- Numerical eigenvalues: illustrative numerical calculation, not empirical.
- Full original GI stability: OPEN_QUESTION.
- Independent verification: NOT YET PERFORMED.
