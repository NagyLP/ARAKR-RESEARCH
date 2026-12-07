# Scalar–Tensor Action Variation and Reduced-Dynamics Audit R1

**Document ID:** ARAKR-EFT-AUDIT-001  
**Date:** 2026-12-07 (Europe/Budapest)  
**Baseline:** master ef20ad453250e6b793509cd6c65fec6994dae44e  
**Classification:** DERIVATION / DIAGNOSTIC SIMULATION — conditional on stated conventions  
**Status:** REVIEW NOTE; NOT AN AUTHORIZED MODEL REVISION

---

## 1. Scope and decision boundary

This note audits the proposed action and the existing homogeneous numerical probe referenced by [Issue #67](https://github.com/NagyLP/ARAKR-RESEARCH/issues/67). It derives what follows from the written action under an explicit convention, checks dimensions, and compares the existing deterministic sign with the action-derived sign in a reduced model.

It does **not** select the intended physical/analogical model, change the action, correct the source equations, modify scalar_tensor_probe.py, or alter the failing test. The numerical comparison is exploratory evidence, not physical validation or independent external review.

## 2. Conventions used for the conditional derivation

For this section only:

- metric signature: $(-+++)$;
- $\hbar=c=1$;
- curvature convention fixed so that for a homogeneous scalar in flat spacetime, $\Box F=-\ddot F$;
- canonical scalar kinetic term as written, with positive physical kinetic energy;
- boundary variations vanish;
- the matter Lagrangian is minimally coupled to $g_{\mu\nu}$.

Let

$$
f(F)=1+\xi F^2
$$

and take the action exactly as currently written:

$$
S=\int d^4x\sqrt{-g}
\left[
\frac{f(F)R}{16\pi G}
-\frac12 g^{\mu\nu}\nabla_\mu F\nabla_\nu F
-V(F)+\mathcal L_m
\right].
$$

These conventions are an audit assumption, not a claim that the project specification has already adopted them.

## 3. Scalar Euler–Lagrange equation

Varying with respect to $F$:

$$
\delta_F S=\int d^4x\sqrt{-g}
\left[
-\nabla^\mu F\nabla_\mu\delta F
-V'(F)\delta F
+\frac{2\xi FR}{16\pi G}\delta F
\right].
$$

After integration by parts and removal of the boundary term:

$$
\boxed{
\Box F-V'(F)+\frac{\xi}{8\pi G}RF=0
}
$$

before adding an external stochastic source.

If the equation is driven by an externally prescribed source $\eta$, the convention must be stated. With the right-hand side written as $+\eta$,

$$
\Box F-V'(F)+\frac{\xi}{8\pi G}RF=\eta.
$$

For a homogeneous field under the $(-+++)$ convention:

$$
\boxed{
\ddot F=-V'(F)+\frac{\xi}{8\pi G}RF-\eta.
}
$$

The draft equation omits $1/(8\pi G)$, unless its $\xi$ is a separately redefined effective coupling. The reduced probe currently uses its input xi directly as the coefficient of $RF$. Those two parameters must not be identified without an explicit normalization convention.

## 4. Metric variation

Define the canonical scalar stress tensor:

$$
T^{(F,\mathrm{can})}_{\mu\nu}
=
\nabla_\mu F\nabla_\nu F
-\frac12 g_{\mu\nu}(\nabla F)^2
-g_{\mu\nu}V(F).
$$

Varying $f(F)R$ gives the non-minimal derivative contribution
$(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)f$. The metric equation following from the displayed action, with no cosmological constant, is therefore

$$
\boxed{
f(F)G_{\mu\nu}
+
(g_{\mu\nu}\Box-\nabla_\mu\nabla_\nu)f(F)
=
8\pi G\left[T^{(m)}_{\mu\nu}
+T^{(F,\mathrm{can})}_{\mu\nu}\right].
}
$$

Since $f=1+\xi F^2$, the derivative term is
$\xi[g_{\mu\nu}\Box(F^2)-\nabla_\mu\nabla_\nu(F^2)]$.

Equivalently,

$$
G_{\mu\nu}
=
\frac{8\pi G}{f(F)}
\left[T^{(m)}_{\mu\nu}+T^{(F,\mathrm{can})}_{\mu\nu}\right]
-
\frac{\xi}{f(F)}
\left[g_{\mu\nu}\Box(F^2)-\nabla_\mu\nabla_\nu(F^2)\right].
$$

Thus the proposed expression $G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G(T^{(m)}_{\mu\nu}+T^{(F)}_{\mu\nu})$, together with the draft's $T^{(F)}_{\mu\nu}$, is not the direct variation of the written action: it omits the factor $f(F)$ multiplying $G_{\mu\nu}$, and the derivative contribution cannot be inserted with the displayed positive coefficient without the corresponding rearrangement, $1/f$, and $1/(8\pi G)$ factors.

If a cosmological constant is intended, it must appear in the action. For example, adding $-2\Lambda/(16\pi G)$ to the bracket (not multiplying it by $f$) adds $+\Lambda g_{\mu\nu}$ to the left-hand side of the metric equation above. The current action contains no such term.

## 5. Conservation statement

Diffeomorphism invariance supplies a Noether identity connecting the metric equation, scalar equation and matter equations. It does not, by itself, prove that the separately named scalar tensor in the draft obeys $\nabla^\mu T^{(F)}_{\mu\nu}=0$.

With non-minimal coupling, derivative terms move between the scalar and gravitational sectors. If $\eta$ is an external stochastic source, it also transfers energy-momentum to or from the modeled scalar sector; a consistent source-sector or external-work accounting is then required. The conservation claim must be written for the complete, consistently defined on-shell system.

## 6. Dimensional audit

In natural units, the action density has mass dimension $M^4$, while $[R]=M^2$ and $[G]=M^{-2}$. Consequently, $R/G$ has dimension $M^4$.

The draft simultaneously says that $F$ is dimensionless and $\xi$ is dimensionless, so $1+\xi F^2$ is dimensionally valid. But then:

- $(\nabla F)^2$ has dimension $M^2$, not $M^4$;
- $m^2F^2$ has dimension $M^2$;
- $\lambda F^4$ is dimensionless if $\lambda$ is dimensionless.

Those terms cannot be added to the $M^4$ Einstein–Hilbert density as written.

If instead $F$ has mass dimension one, the canonical kinetic term and the stated quadratic/quartic potential can have dimension $M^4$, but $\xi$ must then have dimension $M^{-2}$, contrary to the current declaration that it is dimensionless.

A dimensionless operational variable can be retained, but a reference scale is required. One consistent parameterization is $\phi=M_*F$, with kinetic term $-\tfrac12 M_*^2(\nabla F)^2$, potential $M_*^4 u(F)$, and a dimensionless non-minimal coefficient $\xi=\zeta M_*^2$ where $[\zeta]=M^{-2}$. The scale $M_*$, the normalized potential $u$, and the coupling convention must be declared rather than silently assumed.

This is a separate blocker from the sign mismatch: even after choosing the sign, the action and field equation are not dimensionally specified until this normalization is fixed.

## 7. Reduced homogeneous dynamics: sign comparison

The existing probe sets $R=-F$ and uses

$$
V'(F)=m^2F+\lambda F^3,
\qquad
\ddot F_{\mathrm{code}}=+V'(F)-\kappa RF+\text{noise}.
$$

Here $\kappa$ denotes the coefficient used directly in the reduced equation. It is **not** asserted to equal the action parameter $\xi$; the action variation gives $\kappa=\xi/(8\pi G)$, subject to the dimensional normalization above.

For the comparison only, take $\kappa=0.5$, $m^2=0.1$, $\lambda=0.01$, and $R=-F$. Then:

| Variant | Deterministic acceleration |
|---|---|
| Existing code | $+0.1F+0.01F^3+0.5F^2$ |
| Action-derived sign under the stated convention | $-0.1F-0.01F^3-0.5F^2$ |

The two deterministic accelerations are exact opposites for this reduced proxy. This is a conditional sign diagnosis, not authority to replace the current implementation.

### 7.1 Effective potential and deterministic bound

For the action-derived reduced sign, define

$$
U_{\mathrm{red}}(F)
=
\frac12m^2F^2+\frac14\lambda F^4+\frac{\kappa}{3}F^3.
$$

Then $U'_{\mathrm{red}}=V'(F)+\kappa F^2$, so the no-noise reduced equation is $\ddot F=-U'_{\mathrm{red}}(F)$. With $\lambda>0$, the quartic term makes $U_{\mathrm{red}}\to+\infty$ as $|F|\to\infty$, and the continuous no-noise system conserves $E=\tfrac12\dot F^2+U_{\mathrm{red}}(F)$. For finite initial energy, its phase-space trajectory is bounded.

The current deterministic sign instead corresponds to acceleration $+U'_{\mathrm{red}}(F)$, or an effective potential $-U_{\mathrm{red}}$, which is unbounded below. This explains why the tested positive-$F$ trajectory is anti-restoring under the current sign. This is a property of the specified reduced proxy and parameters, not a theorem about the unselected full scalar–tensor model.

### 7.2 Exploratory seeded comparison

Parameters: $F_0=1$, $\dot F_0=0$, $m^2=0.1$, $\lambda=0.01$, reduced $\kappa=0.5$, $dt=0.01$, 500 updates, noise scale 0.01, seed 123. The stochastic term was the same symmetric Cauchy proxy used by the current implementation; for the action-derived equation its sign was reversed as required by the displayed right-hand-side convention.

| Run | Result |
|---|---|
| Existing code recurrence | Reproduces the non-finite runaway; the independent recurrence reached non-finite velocity during the 500-step run. GitHub's explicit pytest run also records Inf and fails. |
| Conditional action-sign recurrence | Remained finite for this seed: $F_{\min}\approx-2.75720$, $F_{\max}=1$, $F_{\mathrm{final}}\approx-2.78145$, $\dot F_{\mathrm{final}}\approx-2.45768$. |

This is one seeded trajectory, not a stability proof. The coupling value is a reduced comparison coefficient, not a value derived from the action's $\xi$. The stochastic law is still a Cauchy proxy, not a Landau sampler.

The following minimal recurrence reproduces the reported conditional path. It intentionally uses a reduced coefficient κ=0.5; it is not the physical action coefficient ξ unless the missing normalization is specified.

```python
import numpy as np

rng = np.random.default_rng(123)
F, dF = 1.0, 0.0
values = []
for _ in range(500):
    values.append(F)
    eta = 0.01 * np.tan(rng.uniform(-np.pi / 2, np.pi / 2))
    R = -F
    acceleration = -(0.1 * F + 0.01 * F**3) + 0.5 * R * F - eta
    F = F + dF * 0.01
    dF = dF + acceleration * 0.01
values = np.asarray(values)
print(values.min(), values.max(), F, dF, np.isfinite(values).all())
```

A separate no-noise velocity-Verlet check of the conditional reduced equation used $F_0=1$, $\dot F_0=0$, $\kappa=0.5$, $m^2=0.1$, and $\lambda=0.01$. At $dt=0.01$ over 500 steps, $F$ stayed in approximately $[-3.0882,1]$ and the numerically computed energy ranged from 0.2191634 to 0.2194366. At $dt=0.005$, the range was approximately $[-3.1032,1]$ and energy ranged from 0.2191658 to 0.2192355. The smaller step reduced the observed energy drift. The opposite-sign no-noise trajectory ran away in the same comparison. These are exploratory integrator checks, not CI tests or physical validation.

## 8. Additional model/specification mismatches

1. **Dimensionality:** the module calls itself a simplified 1D+1D SPDE, but it contains only a time array and one scalar $F(t)$. There is no spatial coordinate, spatial grid, spatial derivative, or metric evolution. The executable model is a homogeneous $0+1$-dimensional ODE probe, not a 1+1-dimensional SPDE.
2. **Noise law versus potential:** adding $\alpha_{\mathrm{stable}}|F|^\alpha$ to $V(F)$ does not by itself make the stochastic forcing $\alpha$-stable or guarantee an $\alpha$-stable stationary distribution. The noise law must be specified independently (including its characteristic function and skewness); the stationary law must then be derived from the corresponding stochastic/Fokker–Planck equation.
3. **Landau terminology:** the implemented sampler is symmetric Cauchy, $\alpha=1,\beta=0$. It is not the skew Landau stable law. A sign reversal leaves the symmetric Cauchy distribution unchanged in law, but that is not true for a skewed Landau law.
4. **Date provenance:** the current EXTENDED_FIELD_THEORY_SPEC.md header says 2026-12-08, while the repository issue, CI evidence and this audit snapshot are dated 2026-12-07 (Europe/Budapest). The document date should be confirmed; it is recorded here as a metadata discrepancy, not silently changed.

## 9. Required decisions before a source correction

1. Select the metric signature and Riemann/Ricci sign convention.
2. Specify whether the action is a physical field theory or a dimensionless analogy, and define the reference scale and dimensions of $F$, $m$, $\lambda$, $\xi$, $R$, $V$, and $\eta$.
3. Confirm whether the scalar equation uses $\xi$ or the action-derived $\xi/(8\pi G)$, and define any rescaled effective coupling.
4. Decide whether $\Lambda$ is present and include its action term if so.
5. Define the stochastic source mathematically: symmetric Cauchy proxy, genuine Landau law, or another specified process; state its increment scaling and coupling to the field.
6. Confirm whether the target is a homogeneous ODE or a spatially resolved SPDE.
7. Re-derive the full metric/scalar system and its Noether identity after those choices.

## 10. Repository impact and status

- No source code or model equation was changed.
- No test was skipped, weakened, clipped, or edited.
- The known pytest failure in Issue #67 remains an actual failure and must remain visible until the model is decided and the implementation is independently derived.
- This note is a conditional derivation and exploratory diagnostic only. It does not resolve Issue #67 or upgrade any evidence to independent validation.

**Conclusion:** under the stated canonical $(-+++)$ convention, the action-derived homogeneous potential force has the opposite sign from the current code. However, the action also has a dimensional normalization gap, an incomplete metric equation, and undefined stochastic/source conventions. A sign-only patch would therefore be premature.
