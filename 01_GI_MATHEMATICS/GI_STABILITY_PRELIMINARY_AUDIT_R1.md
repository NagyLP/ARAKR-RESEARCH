# GI Original Dynamics — Preliminary Mathematical Audit R1

**Source baseline:** MASTER-R1 (2026-12-04), as transcribed into research/GI/ORIGINAL_MODEL.md  
**Classification:** THEORETICAL (conditional derivations) + OPEN_QUESTION  
**Scope:** algebraic and dimensional audit of the supplied original equations only. This is not a complete GI model specification or a stability proof for the coupled system.

## 1. Equations under review

The handover gives:

\[
K(t)=0.42E(t)+0.31I(t)+0.27D(t),
\]
\[
R(t)=K(t)^{\gamma(t)},
\]
\[
R_{macro}(t)=\alpha E(t)+\beta I(t)+\delta D(t),
\]
\[
Luck(t)=\int_0^t R_{macro}(\tau)O(\tau)\,d\tau,
\]
with recurrences transcribed as:

\[
E_{t+1}=E_t+\varepsilon_1(Luck-E),
\]
\[
I_{t+1}=I_t+\varepsilon_2R_{macro},
\]
\[
D_{t+1}=D_t+\varepsilon_3Luck\,H9.
\]

The recurrence lines omit explicit time arguments on Luck, R_macro, and H9. In the conditional derivations below, L_t, M_t, and h_t denote the values supplied to the recurrence at step t; this notation does not resolve the original model's indexing.

## 2. Immediate dimensional constraints

### 2.1 Weighted state K

The coefficients 0.42, 0.31, and 0.27 are positive and sum to 1. If E, I, and D are all non-negative and measured on the same scale with the same physical unit, then K is a convex combination:

\[
\min(E,I,D)\leq K\leq\max(E,I,D).
\]

If the variables have different units or incompatible scales, this interpretation is invalid until a normalization is specified. The weights alone do not perform unit conversion.

### 2.2 Power law R = K^gamma

A dimensionally clean power law requires dimensionless K, or an explicit reference scale such as (K/K_0)^{gamma(t)}. If K carries units and gamma(t) varies, the unit of R would vary with time, which is not an acceptable physical interpretation without a separate convention. The reference scale is a possible future formalization, not part of the original equation.

### 2.3 GI_original ratio

Y_discretionary / Capital_total is dimensionless only if both are amounts in the same currency basis and period convention. If Y_discretionary is an income flow (currency/time) and Capital_total is a stock (currency), the ratio has units of inverse time. That may be meaningful as a rate, but the income period and annualization convention must be stated.

### 2.4 Luck integral and recurrence consistency

The units of Luck are the product of the units of R_macro, O, and time. Since the E recurrence subtracts E from Luck, they must have matching units (and a common time basis) before subtraction. This is not established by the current handover.

For the I recurrence, epsilon2 * R_macro must have the units of I. For the D recurrence, epsilon3 * Luck * H9 must have the units of D. H9 is not defined in the available specification.

## 3. Conditional result for the E branch

Temporarily treat L_t as a prescribed external input:

\[
E_{t+1}=(1-\varepsilon_1)E_t+\varepsilon_1L_t.
\]

For constant L_t=L, the fixed point is E*=L, provided epsilon1 is nonzero. The error e_t=E_t-L obeys:

\[
e_{t+1}=(1-\varepsilon_1)e_t.
\]

Therefore this scalar branch is asymptotically contracting exactly when:

\[
|1-\varepsilon_1|<1\quad\Longleftrightarrow\quad 0<\varepsilon_1<2.
\]

For 0 < epsilon1 <= 1, convergence is non-oscillatory for a constant target. For 1 < epsilon1 < 2, the error alternates sign while decaying. At epsilon1=2, the error magnitude is unchanged; for epsilon1>2, it grows. This is a result about the isolated E filter with an exogenous target, not about the coupled GI system.

For a bounded time-varying input L_t, the same stable scalar filter has bounded-input/bounded-state behavior when 0 < epsilon1 < 2; the exact tracking error depends on the input variation.

## 4. Conditional result for the I branch

The recurrence gives the exact partial-sum identity:

\[
I_n=I_0+\varepsilon_2\sum_{k=0}^{n-1}M_k.
\]

If epsilon2 > 0 and there are constants m > 0 and N such that M_k >= m for every k >= N, then:

\[
I_n\geq I_N+\varepsilon_2m(n-N),
\]

so I_n diverges at least linearly. No damping term appears in the supplied I recurrence.

Conversely, if M_k >= 0, epsilon2 > 0, and I_n is bounded above, then the non-decreasing partial sums sum M_k must be bounded; hence sum_{k=0}^\infty M_k is finite and M_k -> 0. This is a necessary condition under those sign assumptions, not a sufficient condition for the full system.

## 5. Conditional result for the D branch

Define Q_k = L_k h_k only as shorthand for the product appearing in the original recurrence. Then:

\[
D_n=D_0+\varepsilon_3\sum_{k=0}^{n-1}Q_k.
\]

If epsilon3 > 0 and Q_k >= q > 0 eventually, D_n diverges at least linearly. If Q_k may change sign, this conclusion does not follow. Because H9 is undefined, the sign, range, and dependencies of Q_k cannot presently be established.

## 6. Luck accumulation

Let f(t)=R_macro(t)O(t). If f(t) >= m > 0 for all sufficiently large t, then:

\[
Luck(t)=\int_0^t f(\tau)\,d\tau
\]

grows without bound at least linearly. If f changes sign or decays sufficiently quickly, boundedness may be possible. No such sign or decay condition is established in the current specification.

## 7. Why the full Jacobian is not yet numerically derivable

A three-variable provisional closure could be written conditionally as:

\[
F(E,I,D)=\begin{bmatrix}
(1-\varepsilon_1)E+\varepsilon_1L(E,I,D)\\
I+\varepsilon_2M(E,I,D)\\
D+\varepsilon_3L(E,I,D)h(E,I,D)
\end{bmatrix}.
\]

But the handover does not establish that Luck, R_macro, or H9 are functions of (E,I,D) alone. Luck is an integral over history and may require an accumulated state; O(t) may be exogenous; H9 has no definition. Thus a closed Markov state vector and its Jacobian cannot yet be claimed.

If and only if the above closure is later justified and differentiable, its Jacobian is:

\[
J=\begin{bmatrix}
1-\varepsilon_1+\varepsilon_1L_E & \varepsilon_1L_I & \varepsilon_1L_D\\
\varepsilon_2M_E & 1+\varepsilon_2M_I & \varepsilon_2M_D\\
\varepsilon_3(hL_E+Lh_E) & \varepsilon_3(hL_I+Lh_I) & 1+\varepsilon_3(hL_D+Lh_D)
\end{bmatrix}.
\]

Local asymptotic stability of a discrete-time fixed point would then require the spectral radius rho(J) < 1. This criterion cannot be applied until the closure, fixed point, derivatives, and parameter values are defined.

## 8. Required source recovery / decisions

1. Recover the exact original gamma(t) formula.
2. Define H9 and determine whether it is a scalar, a function, a state, or an external input.
3. Fix the time grid and relation between continuous Luck(t) and discrete recurrence index t.
4. Define units/scales and parameter dimensions for every variable and coefficient.
5. Establish whether O(t) is exogenous, endogenous, bounded, and sign-constrained.
6. State admissible parameter ranges, especially for epsilon1, epsilon2, and epsilon3.
7. Only then derive the coupled Jacobian and test stability of the full model.

## 9. Synthetic probe status

A small script tests isolated recurrence properties for constant exogenous inputs. It does not instantiate the complete GI system and does not establish empirical predictive power.

- Code: 04_IMPLEMENTATIONS/Python/gi_recurrence_probe.py
- Tests: 05_VALIDATION/test_gi_recurrence_probe.py
- Classification: synthetic algebraic checks.
- Status: local execution completed; 5 tests passed. Not independently verified.
