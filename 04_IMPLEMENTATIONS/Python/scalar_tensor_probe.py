"""
Scalar-Tensor Field Dynamics Probe - ARAKR Analogical Mapping (R2, action-derived).

Document reference: 01_GI_MATHEMATICS/EXTENDED_FIELD_THEORY_SPEC.md
Audit reference:    01_GI_MATHEMATICS/SCALAR_TENSOR_VARIATION_AUDIT_R1.md (Issue #67)
Classification: PROPOSED_ARCHITECTURE / NUMERICAL PROBE
Revision: R2 - sign convention derived from the action; dimensional ledger declared.

DECLARED CONVENTIONS (these are conventions, not recovered physics):
  C1  metric signature (-+++); hbar = c = 1; boundary variations vanish.
  C2  homogeneous field: Box F = -F_ddot.  This module is a 0+1 dimensional ODE
      probe. It is NOT a 1+1 dimensional SPDE and NOT a GR solver: there is no
      spatial grid and no metric evolution.
  C3  reference scale M_* declared: phi = M_* F (F dimensionless),
      V(phi) = M_*^4 u(F), u(F) = 0.5*mu2*F^2 + 0.25*lam*F^4,
      R = M_*^2 rho, time tau = M_* t.  All probe parameters are dimensionless.
  C4  kappa is the EFFECTIVE dimensionless coupling kappa = xi * Mpl^2 / M_*^2
      with Mpl^2 = 1/(8*pi*G).  kappa is NOT the action parameter xi.
      The keyword `xi` is retained only as a backward-compatible alias for kappa.
  C5  curvature proxy rho = -k*F (k=1 default). This is an ANALOGY, not a Ricci
      scalar computed from a metric. With this proxy the coupling force
      -kappa*k*F^2 is one-directional (always negative for kappa,k>0); it TILTS
      the potential, it does not restore. Confinement comes from the quartic.
  C6  stochastic source: symmetric Cauchy proxy (alpha=1, beta=0), NOT the skew
      Landau law. Infinite variance. The name `landau_noise` is kept for API
      compatibility only.
  C7  right-hand-side convention: Box F - V'(F) + kappa*R*F = eta, hence
      F_ddot = -V'(F) + kappa*R*F - eta.

DERIVED EQUATION (see audit Section 3 and the R2 derivation note):
      F_ddot = -(mu2*F + lam*F^3) - kappa*k*F^2 - eta = -U'(F) - eta
      U(F)   = 0.5*mu2*F^2 + 0.25*lam*F^4 + (kappa*k/3)*F^3

The R1 implementation used +V'(F) - kappa*R*F + eta, i.e. exactly the opposite
acceleration. That sign makes the effective potential -U, unbounded below, and
produces a finite-time runaway (Issue #67). The R1 behaviour is PRESERVED here
under convention="legacy_r1" so the archived failure evidence stays reproducible.
"""
from __future__ import annotations

import argparse
import sys

import numpy as np

CONVENTIONS = ("action_r2", "legacy_r1")
INTEGRATORS = ("verlet", "euler")


def landau_noise(scale: float, rng: np.random.Generator) -> float:
    """Symmetric Cauchy proxy (alpha=1, beta=0), NOT a Landau sampler.

    Kept under the historical name for API compatibility. The law is symmetric
    and heavy-tailed with infinite variance; a sign flip leaves it unchanged in
    law, which is NOT true for a skewed Landau law.
    """
    u = rng.uniform(-np.pi / 2, np.pi / 2)
    return scale * np.tan(u)


cauchy_proxy_noise = landau_noise


def potential_derivative(F: float, m2: float, lam: float) -> float:
    """u'(F) for u(F) = 0.5*m2*F^2 + 0.25*lam*F^4 (dimensionless)."""
    return m2 * F + lam * F**3


def curvature_analogy(F: float, k: float = 1.0) -> float:
    """Dimensionless curvature PROXY rho = -k*F. Not a metric-derived Ricci scalar."""
    return -k * F


def effective_potential(F, m2: float, lam: float, kappa: float, k: float = 1.0):
    """U(F) = 0.5*m2*F^2 + 0.25*lam*F^4 + (kappa*k/3)*F^3, so that F_ddot = -U'(F)."""
    return 0.5 * m2 * F**2 + 0.25 * lam * F**4 + (kappa * k / 3.0) * F**3


def deterministic_acceleration(F, m2: float, lam: float, kappa: float,
                               k: float = 1.0, convention: str = "action_r2"):
    """Deterministic part of F_ddot, without the stochastic source."""
    R = curvature_analogy(F, k)
    V_prime = potential_derivative(F, m2, lam)
    legacy = V_prime - kappa * R * F          # R1 expression, preserved verbatim
    if convention == "legacy_r1":
        return legacy
    if convention == "action_r2":
        return -legacy                        # action-derived sign (C7)
    raise ValueError("unknown convention: %r" % (convention,))


def _resolve_coupling(xi, kappa):
    if xi is not None and kappa is not None:
        raise ValueError("pass either kappa or its alias xi, not both")
    value = kappa if kappa is not None else xi
    if value is None:
        raise ValueError("kappa (or its alias xi) is required")
    return value


def evolve_field_full(
    F0: float,
    dF0: float,
    xi=None,
    steps: int = 500,
    dt: float = 0.01,
    noise_scale: float = 0.01,
    m2: float = 0.1,
    lam: float = 0.01,
    seed: int | None = None,
    *,
    kappa=None,
    k: float = 1.0,
    convention: str = "action_r2",
    integrator: str = "verlet",
) -> dict:
    """Evolve the homogeneous probe and return the full state record.

    convention="action_r2" (default): F_ddot = -U'(F) - eta   (derived, C7)
    convention="legacy_r1":           F_ddot = +U'(F) + eta   (R1, Issue #67)

    integrator="verlet": velocity-Verlet (symplectic for eta=0), noise held
        constant over the step and split half/half between the two kicks.
    integrator="euler": the R1 forward-Euler update order, bit-compatible with
        the archived R1 runs when combined with convention="legacy_r1".

    No clipping, no renormalisation, no silent NaN repair is applied anywhere.
    """
    if convention not in CONVENTIONS:
        raise ValueError("unknown convention: %r" % (convention,))
    if integrator not in INTEGRATORS:
        raise ValueError("unknown integrator: %r" % (integrator,))
    kap = _resolve_coupling(xi, kappa)
    sign = 1.0 if convention == "legacy_r1" else -1.0

    rng = np.random.default_rng(seed)
    times = np.zeros(steps)
    F_values = np.zeros(steps)
    dF_values = np.zeros(steps)

    F = F0
    dF = dF0
    with np.errstate(over="ignore", invalid="ignore"):
        for i in range(steps):
            times[i] = i * dt
            F_values[i] = F
            dF_values[i] = dF

            acc = deterministic_acceleration(F, m2, lam, kap, k, convention)
            noise = landau_noise(noise_scale, rng)
            a_tot = acc + sign * noise

            if integrator == "euler":
                F = F + dF * dt
                dF = dF + a_tot * dt
            else:
                dF_half = dF + 0.5 * dt * a_tot
                F = F + dF_half * dt
                acc_next = deterministic_acceleration(F, m2, lam, kap, k, convention)
                dF = dF_half + 0.5 * dt * (acc_next + sign * noise)

    return {"times": times, "F": F_values, "dF": dF_values,
            "kappa": kap, "convention": convention, "integrator": integrator}


def evolve_field(F0, dF0, xi=None, steps: int = 500, dt: float = 0.01,
                 noise_scale: float = 0.01, m2: float = 0.1, lam: float = 0.01,
                 seed: int | None = None, *, kappa=None, k: float = 1.0,
                 convention: str = "action_r2", integrator: str = "verlet"):
    """Backward-compatible wrapper: returns (times, F_values)."""
    out = evolve_field_full(F0, dF0, xi, steps, dt, noise_scale, m2, lam, seed,
                            kappa=kappa, k=k, convention=convention, integrator=integrator)
    return out["times"], out["F"]


def energy(F, dF, m2: float, lam: float, kappa: float, k: float = 1.0):
    """E = 0.5*dF^2 + U(F). Conserved when eta = 0 under the action convention."""
    return 0.5 * np.asarray(dF)**2 + effective_potential(F, m2, lam, kappa, k)


def main() -> int:
    parser = argparse.ArgumentParser(description="Scalar-tensor probe (ARAKR analogical mapping)")
    parser.add_argument("--kappa", "--xi", dest="kappa", type=float, default=0.5,
                        help="EFFECTIVE dimensionless coupling kappa (not the action xi)")
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--dt", type=float, default=0.01)
    parser.add_argument("--noise-scale", type=float, default=0.01)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--convention", choices=CONVENTIONS, default="action_r2")
    parser.add_argument("--integrator", choices=INTEGRATORS, default="verlet")
    args = parser.parse_args()

    times, F_values = evolve_field(
        F0=1.0, dF0=0.0, kappa=args.kappa, steps=args.steps, dt=args.dt,
        noise_scale=args.noise_scale, m2=0.1, lam=0.01, seed=args.seed,
        convention=args.convention, integrator=args.integrator,
    )
    print("Scalar-Tensor Probe R2 - kappa=%s, convention=%s, integrator=%s, steps=%d"
          % (args.kappa, args.convention, args.integrator, args.steps))
    print(f"F mean:   {np.mean(F_values):.6f}")
    print(f"F std:    {np.std(F_values):.6f}")
    print(f"F max:    {np.max(np.abs(F_values)):.6f}")
    print(f"F final:  {F_values[-1]:.6f}")
    if np.any(~np.isfinite(F_values)):
        print("WARNING: NaN or Inf detected in field evolution.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
    
