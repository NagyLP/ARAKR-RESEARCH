# GI State-Space Closure and Dimensional Consistency Audit R1

**Audit ID:** ARAKR-GI-STATE-SPACE-002  
**Date:** 2026-12-05 (Europe/Budapest)  
**Baseline:** MASTER-R1, transcribed in `research/GI/ORIGINAL_MODEL.md`  
**Classification:** THEORETICAL / SPECIFICATION AUDIT  
**Status:** PARTIAL — original model remains under-specified  
**Branch:** `research/gi-state-space-dimension-audit-r1`  
**Relation to prior work:** Supplements, but does not replace, `GI_STABILITY_PRELIMINARY_AUDIT_R1.md` and `GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`.

## 1. Executive finding

The available MASTER-R1 transcription contains equations, but does not yet define a mathematically closed dynamical system.

The unresolved items include the full `gamma(t)` formula and the mathematical operationalization of `H9`. The current transcription also leaves open:

1. whether E, I, D and Luck use compatible physical units or normalized scales;
2. whether `t` in the integral is physical time while `t+1` in the recurrences is a discrete step;
3. whether the recurrence inputs are evaluated at step t, step t+1, or sequentially after another state has already been updated;
4. whether O and the still-unmapped H9 input are exogenous sequences, functions of the current state, or additional dynamic states;
5. whether the accumulated Luck integral is the complete memory variable;
6. how `GI_original = Y_discretionary / Capital_total` is connected to E, I, D, K, R, or R_macro.

Consequently, a unique state vector, transition function, Jacobian, fixed-point set, or stability verdict for the original GI model cannot yet be derived. The 4-state construction in the coupled-feedback note is a useful candidate closure, but it is conditional and must not be relabelled as the original model.

## 2. Original equations preserved as transcribed

\[
GI_{\mathrm{original}}(t)=
\frac{Y_{\mathrm{discretionary}}(t)}
     {Capital_{\mathrm{total}}(t)}
\]

\[
K(t)=0.42E(t)+0.31I(t)+0.27D(t)
\]

\[
R(t)=K(t)^{\gamma(t)}
\]

\[
R_{\mathrm{macro}}(t)=
\alpha E(t)+\beta I(t)+\delta D(t)
\]

\[
Luck(t)=\int_0^t R_{\mathrm{macro}}(\tau)O(\tau)\,d\tau
\]

The recurrence lines in the handover are:

\[
E(t+1)=E(t)+\varepsilon_1(Luck-E)
\]

\[
I(t+1)=I(t)+\varepsilon_2R_{\mathrm{macro}}
\]

\[
D(t+1)=D(t)+\varepsilon_3Luck\,H9
\]

The missing time arguments are intentionally not silently repaired here. All later indexed forms are explicit analysis conventions, not corrections to the source transcription.


### 2.1 Source reconciliation and notation provenance

The repository baseline file `research/GI/ORIGINAL_MODEL.md` is a partial transcription. Its recurrence shorthand omits time arguments on Luck and R_macro and does not fully specify H9.

A separate Library source, *UPN-REPORT – BRANCH JELENTÉS*, investigation ID `UPN-ARAKR-2026-001`, contains the relevant source-level statements in Sections 4.5–4.6. The report itself states that it is based on partial Branch material, does not have the full raw conversation export, and cannot authenticate all original server-side timestamps. It is therefore the strongest located source record for the present audit, but not a complete raw-Branch export.

The UPN report provides two material clarifications:

1. **Semantic meaning of the dynamic-exponent components:** `M_4` is described as a 4w5 analogy (creativity/whimsy); `H_9` as a 9w1 analogy (stability/harmonization). These are descriptive analogies, not calibrated numeric parameters or mathematical functions.
2. **Explicit recurrence indexing:** Section 4.6 writes the E, I, and D recurrences with current-step `Luck(t)` and `R_macro(t)` inputs. This is direct support in the UPN report for the same-step interpretation used in the conditional I-branch proof. The remaining limitation is source provenance: the UPN report is partial, not the complete raw Branch.

The full `gamma(t)` expression is still identified as format-damaged in UPN Section 4.5. The report does not supply a recoverable formula.

The corrected source conclusion is:

- `Luck(t)` and `R_macro(t)` are explicit in UPN Section 4.6.
- The current-step interpretation for the recurrence is documented in that report, subject to its partial-source limitation.
- `H_9` is **semantically described**, not wholly undefined: it is a 9w1 stability/harmonization analogy. Its mathematical operationalization remains missing: no scalar mapping, formula, scale, units, domain, dependencies, or time law are supplied.
- `M_4` has the corresponding 4w5 creativity/whimsy analogy, but no calibrated mathematical mapping.
- `gamma(t)` remains unrecoverable from the available sources.
- The discrete index n and forward-Euler accumulator remain analysis conventions, not recovered original equations.

The 2026-11-01 mathematical reconstruction independently repeats the same-step recurrence notation and also records its own partial-source limitation. It is corroborating material, not a substitute for the UPN report or the complete original Branch.

The reconstruction also separates the original A-D model layer from later E-F operationalizations. The later GI index/output equations must not be substituted into the original E/I/D equations or treated as mathematically equivalent.


## 3. Dimensional consistency

### 3.1 Weighted state K

The numeric weights are positive and satisfy:

\[
0.42+0.31+0.27=1.
\]

If the coefficients are dimensionless, the sum defining K requires E, I and D to have the same unit and compatible scale:

\[
[E]=[I]=[D]=[K]=X.
\]

Under that condition, K is a convex combination and lies between the smallest and largest of E, I and D. The weights do not perform unit conversion. If E, I and D measure different quantities, the equation is not dimensionally defined until each input is normalized or converted to a common scale.

### 3.2 Power law R = K^gamma

For a real-valued, potentially time-varying `gamma(t)`, a clean dimensionless power law requires K to be dimensionless and, for a general real exponent, positive.

If K carries a physical unit, the expression should not be treated as an ordinary dimensionless response without an explicit reference scale. A possible future normalized form is:

\[
R(t)=\left(\frac{K(t)}{K_0}\right)^{\gamma(t)},
\qquad K_0>0.
\]

This is a dimensional repair candidate only. It is not asserted to be part of MASTER-R1. The domain of K and the range/definition of `gamma(t)` remain unresolved.

### 3.3 Macro-resonance sum

Let \([R_{\mathrm{macro}}]=Q\). Each term in the sum must have unit Q:

\[
[\alpha][E]=[\beta][I]=[\delta][D]=Q.
\]

If E, I and D share unit X, then:

\[
[\alpha]=[\beta]=[\delta]=Q/X.
\]

If all state variables and the macro-resonance output have explicitly normalized dimensionless scales, these coefficients may be dimensionless. That normalization must be declared; it cannot be inferred merely from the equation.

### 3.4 Luck integral and E recurrence

From the integral:

\[
[Luck]=[R_{\mathrm{macro}}][O]T=Q[O]T,
\]

where T denotes the unit of physical time.

The E recurrence subtracts E from Luck. Therefore:

\[
[Luck]=[E]=X.
\]

For the integral this implies:

\[
[O]=\frac{X}{QT}.
\]

The gain `epsilon1` is dimensionless because it multiplies a difference with the same unit as E. Without compatible Luck and E units, the subtraction is undefined.

### 3.5 I and D recurrences

For the I update:

\[
[\varepsilon_2][R_{\mathrm{macro}}]=[I].
\]

If \([I]=X\) and \([R_{\mathrm{macro}}]=Q\):

\[
[\varepsilon_2]=X/Q.
\]

For the D update:

\[
[\varepsilon_3][Luck][H9]=[D].
\]

If \([Luck]=[D]=X\), this reduces to:

\[
[\varepsilon_3][H9]=1.
\]

This does not prove that H9 is dimensionless. Its unit depends on the unit convention for epsilon3 and must be fixed from the authoritative H9 definition.


### 3.6 GI_original ratio

The ratio is dimensionless only if numerator and denominator are measured as compatible monetary amounts on the same currency and valuation basis.

If discretionary income is a flow with unit currency/time and total capital is a stock with unit currency, the ratio has unit \(T^{-1}\). It may then be interpreted as a rate, but the period/annualization convention must be explicit. The phrase “income” alone is not enough to decide which case applies.


### 3.7 Explicit normalized-state consistency check

A useful special case is the common proposal that E, I, D, and R_macro are dimensionless normalized states and O is also dimensionless. Then:

\[
[Luck]=[R_{\mathrm{macro}}][O]T=T.
\]

But the E recurrence contains `Luck(t)-E(t)`; its two terms would have units T and 1, respectively. That subtraction is undefined. Because the mismatch occurs inside the parentheses, changing the numerical value of a dimensionless `epsilon1` cannot repair it.

At least one explicit convention is required, for example:

- define O with inverse-time units so the integral Luck is dimensionless; or
- introduce a declared reference time \(T_0>0\) and use a normalized quantity \(Luck/T_0\) in the E update.

Both are possible dimensional repairs, not original equations. The 2026-11-01 reconstruction independently calls out this specific mismatch in the dimensionless R_macro/O case.



## 4. Time-index and integration consistency

The repository's partial MASTER-R1 transcription combines a continuous integral with recurrence notation `t+1`. UPN-REPORT Section 4.6 explicitly writes `Luck(t)` and `R_macro(t)` on the right-hand sides of the E/I/D recurrences; the 2026-11-01 reconstruction repeats this same-step notation. Therefore the same-step input interpretation is documented in two partial-source records. The full raw original Branch is still needed to authenticate the exact chronology and update order beyond those records, while the time grid and meaning of one step remain unspecified. These are distinct interpretations:

- **Continuous time:** t is physical time; the E/I/D equations need a differential or sampled-data interpretation.
- **Discrete unit steps:** t is a step index; the integral's time unit and the meaning of a one-step interval must be specified.
- **Discrete steps with physical interval:** \(t_n=n\Delta t\), where \(\Delta t>0\) carries physical time.

For a forward-Euler candidate only, define:

\[
L_n=Luck(t_n),\qquad
M_n=R_{\mathrm{macro}}(t_n).
\]

Then the integral accumulator is approximated by:

\[
L_{n+1}=L_n+\Delta t\,M_nO_n.
\]

This is an explicit discretization choice, not a recovered original rule. It assumes the integrand is sampled at the beginning of each interval. A midpoint, trapezoidal, delayed, or other sampling convention gives a different discrete model.

A reproducible specification must also say whether all right-hand-side values are read from the same old state \(x_n\). The matrix in the coupled-feedback audit assumes simultaneous/Jacobi updates. Sequentially updating E and then using the updated E in I or Luck produces a different transition map.

The lower integration limit 0 implies \(L(0)=0\) if Luck is exactly the stated integral and no offset is intended. A non-zero initial Luck requires an explicit baseline/offset convention.

## 5. Minimum state-space closure

A possible minimum augmented state is:

\[
x_n=[E_n,I_n,D_n,L_n]^T.
\]

It is Markovian only if all quantities needed at step n can be computed from the current state and declared exogenous inputs. In particular:

- \(M_n=\alpha E_n+\beta I_n+\delta D_n\) is a current-state function under the transcribed macro equation.
- \(O_n\) may be a declared exogenous input sequence or a specified function of current state/time.
- The H9 symbol has a documented 9w1 stability/harmonization analogy, but no operational scalar/function is specified. Until that mapping is recovered, it can only be represented abstractly as an unresolved input; whether it is exogenous, endogenous, fixed, or time-varying is unknown.
- If O or the operationalized H9 input has its own internal dynamics, that state must be added.
- If either input depends on unrepresented history, the state must be augmented or the system is not Markov in the proposed four coordinates.
- L is sufficient for the integral memory only if the stated integral is the complete history dependence.

The variable `gamma(t)` appears in the R equation but does not appear in the three transcribed E/I/D updates. It must not be inserted into the recurrence Jacobian unless an additional original equation establishes that coupling. If gamma is merely an exogenous output parameter, it need not be a state; if it is endogenous, its defining relation and any required state must be supplied.

There is also no provided mapping from `Y_discretionary` and `Capital_total` to E, I, D, K, R, or Luck. Thus the original GI ratio is currently a separately recorded observable/definition, not a closed output equation of the E/I/D recurrence system.

## 6. Candidate forward-Euler closure — explicitly not original

For comparison with the existing coupled-feedback audit, one candidate set of assumptions is:

- \(M_n=\alpha E_n+\beta I_n+\delta D_n\);
- \(O_n=O>0\) and \(H9_n=h>0\) are constants;
- \(\Delta t>0\);
- all updates use old-step values;
- \(\varepsilon_1,\varepsilon_2,\varepsilon_3>0\).

Then:

\[
E_{n+1}=E_n+\varepsilon_1(L_n-E_n)
\]
\[
I_{n+1}=I_n+\varepsilon_2M_n
\]
\[
D_{n+1}=D_n+\varepsilon_3hL_n
\]
\[
L_{n+1}=L_n+\Delta t\,OM_n.
\]

The state matrix is the one recorded in
`GI_COUPLED_FEEDBACK_CONDITIONAL_AUDIT_R1.md`. Under its stated non-negativity conditions and non-trivial \((\alpha,\beta,\delta)\), that candidate matrix has spectral radius greater than one.

This audit does not broaden that theorem. In particular, it does not establish a result for negative, sign-changing, delayed, time-varying, or state-dependent O/H9; nor does it establish that this closure is the intended original GI model.

### 6.1 Fixed-point conditions for this candidate

At a time-invariant fixed point, with nonzero gains, the recurrence equations require:

\[
L^*=E^*,\qquad M^*=0,\qquad L^*h=0.
\]

Because \(h>0\), these imply:

\[
L^*=E^*=0,\qquad
\alpha E^*+\beta I^*+\delta D^*=0.
\]

If all of \(\alpha,\beta,\delta\) are strictly positive and the state domain is non-negative, then \(I^*=D^*=0\) as well. If some macro coefficients are zero, components attached only to zero coefficients are not eliminated by this equation alone.

This is a necessary-condition calculation for the stated candidate closure. It is not a classification of fixed points of the original model.


## 7. Original I-branch conditional exponential lower bound (no Luck closure)

UPN-REPORT Section 4.6 explicitly writes the I recurrence with the current-step macro input; the 2026-11-01 reconstruction repeats the same form:

\[
I_{t+1}=I_t+\varepsilon_2R_{\mathrm{macro}}(t),
\qquad
R_{\mathrm{macro}}(t)=\alpha E_t+\beta I_t+\delta D_t.
\]

Assume, for every \(t\ge0\):

\[
E_t\ge0,\qquad D_t\ge0,
\]
\[
\alpha\ge0,\quad \delta\ge0,\quad \beta>0,\quad \varepsilon_2>0,
\]
and \(I_0>0\).

No separate assumption \(I_t\ge0\) is needed: the recurrence and these conditions imply that I remains strictly positive.

Then:

\[
R_{\mathrm{macro}}(t)
=\alpha E_t+\beta I_t+\delta D_t
\ge \beta I_t.
\]

Substitution gives:

\[
I_{t+1}
=I_t+\varepsilon_2R_{\mathrm{macro}}(t)
\ge(1+\varepsilon_2\beta)I_t.
\]

Let \(q:=1+\varepsilon_2\beta>1\) and \(g_t:=\alpha E_t+\delta D_t\ge0\). The base case is \(I_0=q^0I_0>0\). If \(I_t\ge q^tI_0>0\), then:

\[
I_{t+1}=qI_t+\varepsilon_2g_t
\ge q^{t+1}I_0>0.
\]

Thus, by induction:

\[
I_t\ge(1+\varepsilon_2\beta)^tI_0>0.
\]

Since \(1+\varepsilon_2\beta>1\), the I component has an exponential lower bound and is unbounded on this admissible trajectory.


### 7.1 Exact discrete solution with non-autonomous E/D inputs

Define the current-step external contribution and self-feedback multiplier:

\[
g_t:=\alpha E_t+\delta D_t,\qquad
q:=1+\varepsilon_2\beta.
\]

Then the original same-step I recurrence is the scalar non-autonomous linear recurrence:

\[
I_{t+1}=qI_t+\varepsilon_2g_t.
\]

For every integer \(t\ge0\), its exact variation-of-constants solution is:

\[
\boxed{
I_t=q^tI_0+
\varepsilon_2\sum_{k=0}^{t-1}q^{\,t-1-k}g_k
}
\]

where the sum is empty at \(t=0\).

**Proof by induction.** At \(t=0\), the expression gives \(I_0\). Suppose it holds at t. Then:

\[
\begin{aligned}
I_{t+1}
&=qI_t+\varepsilon_2g_t\\
&=q\left(q^tI_0+
\varepsilon_2\sum_{k=0}^{t-1}q^{\,t-1-k}g_k\right)
+\varepsilon_2g_t\\
&=q^{t+1}I_0+
\varepsilon_2\sum_{k=0}^{t}q^{\,t-k}g_k.
\end{aligned}
\]

This is the same expression with t replaced by t+1, completing the induction.

When \(\alpha,\delta\ge0\) and \(E_t,D_t\ge0\), each \(g_t\ge0\). If also \(\varepsilon_2>0\), \(\beta>0\), then \(q>1\), and the sum is non-negative. The exact solution therefore immediately yields \(I_t\ge q^tI_0\).

If every \(g_k=0\) up to step \(t-1\), equality holds. If any \(g_k>0\) in that interval, the lower bound is strict.

### 7.2 Boundary cases — limits of the growth conclusion

- **\(\beta=0\):** \(q=1\), so
  \[
  I_t=I_0+\varepsilon_2\sum_{k=0}^{t-1}g_k.
  \]
  The I self-feedback no longer supplies an exponential multiplier. With \(g_k=0\) throughout, I is constant; with positive external inputs it may still increase.
- **\(\beta<0\):** if \(0<q<1\) and \(g_k=0\), the I self-feedback contracts geometrically. With nonzero external forcing, the total trajectory depends on the forcing sequence; no universal decay claim is made.
- **Sign-changing or negative \(g_k\):** the non-negative-sum argument fails, so the lower bound need not hold.

The \(\beta>0\) assumption is therefore essential to the *self-feedback-driven exponential lower bound*, not a claim that all other parameter regimes are bounded.
 This conclusion requires no discrete Luck-state closure, no assumption about O, no mathematical H9 operationalization, and no use of the proposed 4×4 matrix. It follows directly from the original I recurrence and the non-negative state/coefficient assumptions.

The argument is stronger than the previously recorded partial-sum result for this parameter subset. It only requires \(\beta>0\), \(\alpha,\delta\ge0\), non-negative E/D, and \(I_0>0\); positivity of I at every later step follows from the recurrence. Strict positivity of all three macro coefficients is unnecessary. It does not apply when \(\beta=0\), when either other contribution can be negative, or when the state domain is not non-negative.

This is a conditional divergence theorem for the I component of the transcribed original recurrence. It is not a universal result for all sign choices and is not, by itself, a full-system Jacobian or global stability analysis.


## 8. Required authoritative definitions before a full Jacobian

The following source decisions are blocking, not optional refinements:

| ID | Required definition | Why it is required |
|---|---|---|
| GI-S01 | Exact `gamma(t)` formula, domain and dependencies | Defines R; determines whether R is merely an output or affects dynamics elsewhere |
| GI-S02 | Operational scalar/function mapping for the H9 9w1 stability/harmonization analogy; units, domain, dependencies and time law | The semantic label is known, but the D-update input cannot be numerically evaluated or differentiated until it is operationalized |
| GI-S03 | Meaning of t, `t+1`, and \(\Delta t\) | Fixes the actual discrete transition and integral approximation |
| GI-S04 | Units/scales for E, I, D, K, R, R_macro, Luck, O and all coefficients | Makes every sum/product/subtraction meaningful |
| GI-S05 | Whether updates are simultaneous or sequential | Fixes the transition function and Jacobian |
| GI-S06 | Exogenous/endogenous status and dependencies of O and H9 | Determines the state dimension and Markov closure |
| GI-S07 | Initial conditions and admissible state/parameter domains | Defines the invariant state space and valid trajectories |
| GI-S08 | Link from E/I/D to Y_discretionary and Capital_total | Connects the recurrence to the GI ratio being modeled |
| GI-S09 | Sign/range and regularity constraints for all gains and coefficients | Required for boundedness, differentiability and stability claims |

Only after these definitions are recovered should the project construct the definitive transition function \(x_{n+1}=F(x_n,u_n)\), derive its Jacobian, solve for fixed points, and test boundedness and local stability.

## 9. Review and validation status

- **Source transcription:** read back from `research/GI/ORIGINAL_MODEL.md`; recurrence and M4/H9 semantics cross-checked against UPN-REPORT Section 4.5–4.6 and the 2026-11-01 reconstruction. Both Library records state/reflect partial Branch provenance, not a complete raw export.
- **Original I-branch exponential bound:** mathematically derived in Sections 7–7.2 under β>0, ε2>0, non-negative E/D, α,δ≥0, and I0>0; I_t>0 follows by induction. Section 7.1 gives the exact closed form; Section 7.2 records β=0 and β<0 boundaries.
- **Regression experiment ARAKR-GI-DYN-003:** EXECUTED — PR #42 Python CI #47571097659 and post-merge #47571182193 both SUCCESS (44 tests each); SHA-02 #47571097698 5/5 and full-header #47571097743 SUCCESS.
- **Dimensional constraints:** derived conditionally in Sections 3–4.
- **Four-state closure:** candidate only, inherited from the separate coupled-feedback audit.
- **Numerical eigenvalue cross-check:** the illustrative 4×4 matrix was recomputed in a local NumPy execution; eigenvalues were approximately \(0,\ 1.67416574,\ 0.92583426,\ 1\), with \(\rho(A)=1.6741657386773943\). This reproduces the illustrative value, not an empirical result.
- **Original full-system Jacobian:** NOT DERIVED.
- **Original full-system stability:** NOT ESTABLISHED.
- **Independent mathematical review:** NOT PERFORMED. Issue #5 remains an external-review request and this document is not a substitute for that review.
- **Empirical validation / predictive performance:** NOT TESTED.

## 10. Next research action

Recover the complete raw Branch export and the damaged original `gamma(t)` expression. For H9, recover the mathematical mapping from its documented 9w1 stability/harmonization analogy to a scalar/function, including units, domain, dependencies and time law. Preserve exact source extracts and provenance. Do not infer the missing formula from the analogy. Once those inputs are available, create a separately versioned formal specification and only then derive the original model's state transition and Jacobian.
