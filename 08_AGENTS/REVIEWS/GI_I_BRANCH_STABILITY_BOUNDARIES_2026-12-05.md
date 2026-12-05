# GI I-Branch Stability Boundary Analysis — 2026-12-05

**Review ID:** ARAKR-GI-I-STAB-002  
**Source equation:** MASTER-R1 transcribed I-branch recurrence  
**Classification:** CONDITIONAL MATHEMATICAL DERIVATION / SYNTHETIC TEST  
**Status:** PASS for the scalar recurrence derivation and tested boundary cases; full GI system remains OPEN  
**Branch:** `research/gi-recurrence-stability-boundaries-r1`

## 1. Equation and reduction

The supplied recurrence is:

[
I_{t+1}=I_t+arepsilon_2(alpha E_t+eta I_t+delta D_t).
]

Define:

[
q=1+arepsilon_2eta,qquad
g_t=alpha E_t+delta D_t.
]

Then:

[
I_{t+1}=qI_t+arepsilon_2g_t.
]

For any prescribed finite input sequence (g_0,dots,g_{n-1}), repeated substitution gives:

[
oxed{I_n=q^nI_0+arepsilon_2
sum_{k=0}^{n-1}q^{n-1-k}g_k.}
]

This is an exact algebraic identity for the scalar recurrence. It is not a closure of the complete GI system: the source definitions and dependencies of (E_t,D_t), Luck, O, and H9 remain unresolved.

## 2. Homogeneous stability classification

For zero forcing (g_t=0):

[
I_n=q^n I_0.
]

The homogeneous perturbation tends to zero if and only if:

[
|q|<1.
]

For (arepsilon_2>0), this is equivalent to:

[
oxed{-rac{2}{arepsilon_2}<eta<0.}
]

The full multiplier regimes are:

| Multiplier | Homogeneous behavior | Interpretation |
|---|---|---|
| (q>1) | positive exponential growth | unstable |
| (q=1) | constant state | neutral |
| (0<q<1) | monotone decay to zero | asymptotically stable |
| (q=0) | state erased after one step | finite-step stable |
| (-1<q<0) | alternating-sign decay | asymptotically stable, oscillatory |
| (q=-1) | sign alternation at constant magnitude | neutral |
| (q<-1) | alternating-sign growth | unstable |

Thus the earlier statement “negative beta with (0<q<1) contracts” was correct but incomplete. Negative (q) also contracts when (-1<q<0), but the sign alternates. At (q=-1) the magnitude does not decay; below (-1) it grows.

For a non-negative initial state, negative (q) generally destroys non-negativity in the zero-forcing case after the first step. Therefore mathematical contraction must not be conflated with preservation of a physically admissible non-negative state domain.

## 3. Constant-forcing equilibrium

For constant (g_t=g) and (eta
eq0), the fixed point solves:

[
I^*=qI^*+arepsilon_2g.
]

Since (1-q=-arepsilon_2eta):

[
oxed{I^*=-rac{g}{eta}.}
]

The exact trajectory is:

[
oxed{I_n=I^*+q^n(I_0-I^*).}
]

Therefore, if (|q|<1), the recurrence converges to (I^*), not generally to zero. When (g>0) and (eta<0), this equilibrium is positive. But for negative (q), transients can alternate and may cross below zero even when both (I_0) and (I^*) are positive.

When (eta=0), (q=1). With constant (g):

[
I_n=I_0+narepsilon_2g.
]

So beta zero means no self-feedback contraction or amplification; it does not mean a constant nonzero external forcing leaves I constant.

For (q=0), the previous state is erased in one step and (I_{t+1}=arepsilon_2 g_t). Under constant forcing this reaches the fixed point after one step.

## 4. Time-varying forcing qualification

For arbitrary time-varying (g_t), the finite-sum identity remains exact. A generic convergence claim cannot be made without assumptions about the forcing sequence. For example, bounded oscillating forcing can produce a bounded non-convergent trajectory even when (|q|<1). If (|q|<1) and (g_t) is bounded, the scalar stable filter is bounded-input/bounded-state, but convergence requires stronger properties of (g_t).

## 5. Synthetic tests added

The regression suite adds:

- zero-forcing cases for (q=-1.1,-1,-0.5,0,0.5,1,1.1);
- exact comparison with (I_n=q^n I_0);
- constant-forcing fixed-point trajectory for stable negative, zero, and positive (q);
- the (eta=0), nonzero constant-forcing linear-growth case.

These tests exercise the recurrence probe in `04_IMPLEMENTATIONS/Python/gi_recurrence_probe.py`; they do not establish that the real GI system uses this exact parameter domain or that all exogenous forcing terms obey the assumed constraints.

## 6. What remains unproved

This report does not establish:
- a complete operational definition of (H9);
- the exact (gamma(t)) law;
- whether Luck and (R_{macro}) are same-step or lagged in every source version;
- a closed Markov state vector containing any required Luck integral state;
- admissible parameter ranges or common units;
- positivity/invariance of the complete ((E,I,D)) state domain;
- the full-system Jacobian or global stability;
- empirical predictive validity.

A full GI stability claim still requires recovered primary-source equations, explicit time indexing, state definitions, units, parameter domains, and a justified closure.

## 7. Conclusion

**ACCEPT:** The exact I-branch solution and the scalar homogeneous stability classification above, conditional on the transcribed recurrence.

**REQUEST MORE SOURCE / INCONCLUSIVE:** Any inference from this scalar branch to global stability, physical admissibility, or predictive validity of the complete GI model.

This is a mathematical extension and targeted synthetic regression suite, not a purported external-agent audit. The Kapitány retains final model acceptance.
