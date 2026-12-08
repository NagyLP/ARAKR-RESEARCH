# Scalar–Tensor Sign Convention — Derivation Record R2

- **Document ID:** ARAKR-EFT-DERIV-R2
- **Date:** 2026-12-08 (Europe/Budapest)
- **Baseline:** master merge `6bbdfe6` (PR #73, 10 checks passed); head commit `b7a9d6f`
- **Supersedes diagnosis in:** `SCALAR_TENSOR_VARIATION_AUDIT_R1.md` (Issue #67, Findings A, B, F, G)
- **Classification:** DERIVATION + EXECUTED_TEST
- **Status:** sign convention and dimensional ledger RESOLVED for the reduced probe;
  theory-level items (metric variation, Lambda, Noether identity, noise law, spatial
  extension) remain OPEN and are tracked separately.
- **Independent review:** NOT PERFORMED.
- **R2.1:** Markdown rendering repair only — display math moved to fenced math blocks,
  inline delimiters corrected, table pipes and literal asterisks escaped.
  No mathematical content, number or claim was changed.

## 1. Scope

This record derives the homogeneous scalar equation from the written action under an
explicitly declared convention set, fixes the dimensional normalization gap, and documents
the executed numerical evidence. It does NOT select a physical theory, does NOT derive the
metric field equation, and does NOT claim empirical validity.

## 2. Declared conventions

| ID | Convention |
|---|---|
| C1 | metric signature (-+++); hbar = c = 1; boundary variations vanish |
| C2 | homogeneous field: `Box F = -F_ddot`. The probe is a 0+1 dimensional ODE, not a 1+1 SPDE and not a GR solver |
| C3 | reference scale `M_*`: `phi = M_* F`, `V(phi) = M_*^4 u(F)`, `R = M_*^2 rho`, `tau = M_* t` |
| C4 | `kappa = xi * Mpl^2 / M_*^2` with `Mpl^2 = 1/(8*pi*G)`; kappa is NOT the action xi |
| C5 | curvature proxy `rho = -k*F` (k = 1 default); an analogy, not a metric-derived Ricci scalar |
| C6 | stochastic source: symmetric Cauchy proxy (alpha=1, beta=0), NOT the skew Landau law |
| C7 | right-hand side: `Box F - V'(F) + kappa*R*F = eta`, hence `F_ddot = -V'(F) + kappa*R*F - eta` |

These are declarations adopted for the R2 probe. They are not recovered physics.

## 3. Action and dimensional ledger

The R1 specification wrote a canonical kinetic term for a dimensionless F, which is
dimensionally inconsistent (audit Finding F). Introducing `M_*` and `phi = M_* F`:

```math
S=\int d^4x\sqrt{-g}\left[\frac{(1+\xi F^2)R}{16\pi G}
-\tfrac12 M_\ast^2 g^{\mu\nu}\nabla_\mu F\nabla_\nu F
-M_\ast^4 u(F)+\mathcal L_m\right],
\qquad u(F)=\tfrac12\mu^2F^2+\tfrac14\lambda F^4 .
```

| Quantity | Dimension | Note |
|---|---|---|
| phi | M | canonical field |
| F, xi, mu^2, lambda, kappa, rho | 1 | dimensionless |
| `V(phi) = M_*^4 u(F)` | M^4 | matches the Einstein–Hilbert density |
| `R = M_*^2 rho` | M^2 | |
| eta (source in the phi equation) | M^3 | `eta_hat = eta / M_*^3` dimensionless |

With this ledger every term of the action density has dimension M^4.

## 4. Variation with respect to F

Three contributions, boundary terms discarded (C1):

1. Kinetic: varying $-\tfrac12 M_\ast^2(\nabla F)^2$ and integrating by parts gives $+M_\ast^2\,\Box F$.
2. Potential: varying $-M_\ast^4 u(F)$ gives $-M_\ast^4 u'(F)$.
3. Non-minimal coupling: the derivative of the coupling term is given below.

```math
\frac{\partial}{\partial F}\left[\frac{(1+\xi F^2)R}{16\pi G}\right]
=\frac{2\xi F R}{16\pi G}=\frac{\xi F R}{8\pi G}.
```

Adding a prescribed source eta on the right-hand side of the phi equation:

```math
M_\ast\Box F-M_\ast^3u'(F)+\frac{\xi F R}{8\pi G M_\ast}=\eta .
```

Dividing by `M_*`:

```math
\Box F-M_\ast^2u'(F)+\frac{\xi}{8\pi G M_\ast^2}RF=\frac{\eta}{M_\ast}.
```

**This reproduces audit Finding B exactly:** the coefficient of RF is `xi/(8*pi*G)`, not xi.

## 5. Non-dimensionalization

With `tau = M_* t` (so `d^2/dt^2 = M_*^2 d^2/dtau^2`), `R = M_*^2 rho`,
`eta_hat = eta/M_*^3`, and `Box F = -M_*^2 F_ddot` for a homogeneous field under C1:

```math
-\ddot F-u'(F)+\kappa\,\rho\,F=\hat\eta,
\qquad \kappa=\frac{\xi}{8\pi G M_\ast^2}=\xi\frac{M_{\rm pl}^2}{M_\ast^2}.
```

```math
\boxed{\ \ddot F=-u'(F)+\kappa\rho F-\hat\eta\ }
```

kappa is dimensionless and is NOT identified with xi. The probe parameter formerly named
`xi` is therefore renamed `kappa`, with `xi` retained only as a backward-compatible alias.

## 6. Curvature proxy and the tilt

With `rho = -k*F` (C5): `kappa*rho*F = -kappa*k*F^2`, hence

```math
\ddot F=-(\mu^2F+\lambda F^3)-\kappa k F^2-\hat\eta .
```

**Correction to the R1 docstring:** the coupling force $-\kappa k F^2$ is negative for
BOTH signs of F. It is a one-directional TILT, not a restoring force. Confinement, when
present, comes from the quartic term.

## 7. Effective potential, energy theorem, boundedness

Define

```math
U(F)=\tfrac12\mu^2F^2+\tfrac14\lambda F^4+\tfrac{\kappa k}{3}F^3,
\qquad U'(F)=\mu^2F+\lambda F^3+\kappa kF^2 .
```

Then $\ddot F=-U'(F)-\hat\eta$ and, with $E=\tfrac12\dot F^2+U(F)$,

```math
\dot E=\dot F\big(\ddot F+U'(F)\big)=-\hat\eta\,\dot F .
```

**Proposition (deterministic boundedness).** If lambda > 0 and eta_hat = 0, then E is
constant and the trajectory is bounded.

*Proof.* E constant implies the motion is confined to `{F : U(F) <= E}`. Since the quartic
term dominates the cubic as `abs(F)` tends to infinity, U(F) tends to +infinity in both
directions, so this sublevel set is compact. Velocity is bounded by `dot F^2 = 2(E - U(F))`. QED.

**Limit of the proposition.** Bounded does not mean small. For `mu^2=0.1`, `lambda=0.01`,
`kappa*k=0.5` the cubic tilt produces a second, deeper well at negative F; the executed
1000-step run reaches F_min = -66.363072 while remaining finite. No boundedness claim is
made for the noisy case: the Cauchy proxy has infinite variance.

## 8. Why the R1 implementation diverged

R1 used $\ddot F=+U'(F)+\hat\eta$, the exact opposite acceleration. Then
$E'=\tfrac12\dot F^2-U(F)$ is conserved and the effective potential $-U$ is unbounded
below: the motion is anti-restoring.

For large F the cubic force dominates, `dot F ~ sqrt(lambda/2) * F^2`, and
$\int^\infty dF/F^2$ converges: the singularity is reached in FINITE time. With
F0 = 1, dot F0 = 0, eta_hat = 0:

```math
T=\int_1^\infty\frac{dF}{\sqrt{2\,[U(F)-U(1)]}}=3.6181\ \text{(dimensionless time)} .
```

U(1) = 0.21916667. The tested run spans 500 * 0.01 = 5.0, which is why the non-finite
values appear near the END of the array.

Acceleration decomposition at F = 1 (`mu^2=0.1`, `lambda=0.01`, `kappa=0.5`, `k=1`):

| term | value |
|---|---|
| u'(1) = 0.1 + 0.01 | +0.11 |
| `kappa*rho*F = 0.5*(-1)*1` | -0.50 |
| **derived F_ddot(1)** | **-0.61** |
| R1 code F_ddot(1) | **+0.61** |

## 9. Integrator

R2 default: velocity-Verlet with the forcing held piecewise constant over the step and
split half/half between the two kicks:

```
v_half = v_n + 0.5*dt*(a_det(F_n) + s*eta_n)
F_{n+1} = F_n + dt*v_half
v_{n+1} = v_half + 0.5*dt*(a_det(F_{n+1}) + s*eta_n)
```

For eta = 0 this is symplectic and second order. The forward-Euler update order is kept
under `integrator="euler"` so the archived R1 and audit trajectories stay reproducible.

**Honest limit:** with Cauchy-distributed forcing this is a piecewise-constant forcing
proxy, not a rigorously defined Levy-driven SDE integrator. No strong/weak convergence
claim is made.

## 10. Executed evidence

Environment: Python 3.10.9, NumPy 2.2.6, pytest 7.4.4 (local sandbox, 2026-12-08).
CI environment differs (Python 3.13, NumPy 2.3.3, pytest 8.4.2); assertions use tolerances
and index ranges rather than bit-exact expectations for that reason.

| Check | Result |
|---|---|
| legacy_r1 + euler, seed 123 | first non-finite index 383 (t = 3.83); F[0:6] = 1, 1, 1.00006165, 1.00017843, 1.00035502, 1.00059110 — identical to the CI log of run #571 |
| legacy_r1 + euler, noise_scale = 0 | first non-finite index 381 -> the runaway is deterministic, not noise-induced |
| action_r2 + euler, seed 123 | all finite; F_min = -2.75720, F_max = 1.0 — reproduces audit Section 7.2 |
| action_r2 + verlet, seed 123 | all finite; F_min = -2.742201 |
| verlet, no noise, dt = 0.01 | E in [0.2191633581, 0.2194366028]; drift 2.732447e-04 — reproduces the audit Verlet range |
| verlet, no noise, dt = 0.005 | E in [0.2191658395, 0.2192354377]; drift 6.959821e-05 |
| drift ratio | 3.926 ~ 4, consistent with second order |
| default 1000 steps, seed 123 | finite; F_min = -66.363072 (tilted well) |
| seed sweep 0..299 | 0 non-finite trajectories (evidence, not a proof) |
| Cauchy proxy, 20000 samples | P(x>0) = 0.5005; P(abs(x)>1) = 0.4937; max abs = 7305.2 |
| pytest module | 47 passed (7 original + 40 new) |
| CLI | action_r2 exit 0; legacy_r1 exit 1 |

## 11. Reproduction

```
PYTHONPATH=04_IMPLEMENTATIONS/Python python -m pytest -q 05_VALIDATION/test_scalar_tensor_probe.py
PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/scalar_tensor_probe.py --seed 123 --steps 1000
PYTHONPATH=04_IMPLEMENTATIONS/Python python 04_IMPLEMENTATIONS/Python/scalar_tensor_probe.py --seed 123 --convention legacy_r1
```

The third command is EXPECTED to exit 1: it reproduces the archived Issue #67 evidence.

## 12. Non-claims and residual open items

Not established by this record:

1. The metric field equation. The written action gives
   `f(F)G_mn + (g_mn Box - nabla_m nabla_n) f(F) = 8*pi*G (T_m + T_F,can)`,
   with `f = 1 + xi F^2`. The draft's `G_mn + Lambda g_mn = ...` is still not the variation
   of the written action. OPEN (audit Finding C).
2. Lambda. No cosmological term exists in the action. OPEN (Finding C).
3. The Noether/Bianchi conservation statement for the separately named T^(F), including
   stochastic-source exchange. OPEN (Finding D).
4. A genuine Landau sampler and the stationary law / Fokker–Planck derivation. The probe
   uses a declared symmetric Cauchy proxy. OPEN (Findings E, H).
5. Spatial extension to a real SPDE and metric evolution. OPEN (Finding G).
6. Empirical validity, calibration, and independent mathematical review. NOT PERFORMED.

## 13. Evidence labels

- Action variation and non-dimensionalization: DERIVATION (this record).
- Boundedness proposition: DERIVATION, conditional on lambda > 0 and eta = 0.
- Numerical values in Section 10: EXECUTED_TEST (local sandbox).
- PR #73 checks: EXECUTED_TEST (GitHub Actions), 10 checks passed at merge `6bbdfe6`.
- Post-merge master Python workflow run number: TO BE FILLED FROM CI UI.
- Physical interpretation of the analog model: HYPOTHESIS.
- Independent review: NOT PERFORMED.

## 14. Acceptance gates

Mathematical acceptance of this derivation requires independent review of Sections 4-8.
Implementation acceptance is supported by the 47-test module and the merged CI evidence.
Neither constitutes acceptance of a final architecture, and no phase lock is changed.

