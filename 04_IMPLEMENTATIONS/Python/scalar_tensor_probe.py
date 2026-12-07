"""
Scalar-Tensor Field Dynamics Probe — ARAKR Analogical Mapping

Document reference: 01_GI_MATHEMATICS/EXTENDED_FIELD_THEORY_SPEC.md
Classification: PROPOSED_ARCHITECTURE / NUMERICAL PROBE
Author: Elsőtiszt
Date: 2026-12-08

This module implements a simplified 1D+1D numerical simulation of the 
corrected scalar-tensor field equations. It is NOT a full GR solver; it 
is a probe to study the qualitative behavior of the F field under 
Landau-distributed stochastic forcing.

Usage:
    python scalar_tensor_probe.py [--xi XI] [--steps N] [--seed S]
"""
from __future__ import annotations

import argparse
import sys
from typing import Callable

import numpy as np


def landau_noise(scale: float, rng: np.random.Generator) -> float:
    """
    Generate Landau-distributed noise (heavy-tailed).
    Approximated via inverse CDF sampling of a stable distribution 
    with alpha=1, beta=0 (Cauchy-like, but with Landau tail behavior).
    """
    # Standard Cauchy as a first-order Landau proxy
    u = rng.uniform(-np.pi / 2, np.pi / 2)
    return scale * np.tan(u)


def potential_derivative(F: float, m2: float, lam: float) -> float:
    """
    V'(F) for V(F) = 0.5 * m^2 * F^2 + 0.25 * lam * F^4
    """
    return m2 * F + lam * F**3


def curvature_analogy(F: float, k: float = 1.0) -> float:
    """
    Simplified curvature proxy: R ~ -k * F
    In full GR, R depends on the metric; here we use a restoring-force 
    analogy for the 1D probe.
    """
    return -k * F


def evolve_field(
    F0: float,
    dF0: float,
    xi: float,
    steps: int,
    dt: float,
    noise_scale: float,
    m2: float,
    lam: float,
    seed: int | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Evolve the F field using a simple Euler-Maruyama scheme for the SPDE:
        d²F/dt² = V'(F) - xi * R * F + noise
    
    Returns:
        times: shape (steps,)
        F_values: shape (steps,)
    """
    rng = np.random.default_rng(seed)
    
    times = np.zeros(steps)
    F_values = np.zeros(steps)
    
    F = F0
    dF = dF0
    
    for i in range(steps):
        times[i] = i * dt
        F_values[i] = F
        
        R = curvature_analogy(F)
        V_prime = potential_derivative(F, m2, lam)
        noise = landau_noise(noise_scale, rng)
        
        d2F = V_prime - xi * R * F + noise
        
        # Euler-Maruyama step
        F = F + dF * dt
        dF = dF + d2F * dt
    
    return times, F_values


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scalar-tensor field dynamics probe (ARAKR analogical mapping)"
    )
    parser.add_argument("--xi", type=float, default=0.5, 
                        help="Non-minimal coupling constant")
    parser.add_argument("--steps", type=int, default=1000, 
                        help="Number of time steps")
    parser.add_argument("--dt", type=float, default=0.01, 
                        help="Time step size")
    parser.add_argument("--noise-scale", type=float, default=0.01, 
                        help="Scale of Landau noise")
    parser.add_argument("--seed", type=int, default=None, 
                        help="Random seed for reproducibility")
    args = parser.parse_args()
    
    times, F_values = evolve_field(
        F0=1.0,
        dF0=0.0,
        xi=args.xi,
        steps=args.steps,
        dt=args.dt,
        noise_scale=args.noise_scale,
        m2=0.1,
        lam=0.01,
        seed=args.seed,
    )
    
    # Basic statistics
    print(f"Scalar-Tensor Probe — xi={args.xi}, steps={args.steps}")
    print(f"F mean:   {np.mean(F_values):.6f}")
    print(f"F std:    {np.std(F_values):.6f}")
    print(f"F max:    {np.max(np.abs(F_values)):.6f}")
    print(f"F final:  {F_values[-1]:.6f}")
    
    # Sanity check: field should not diverge to infinity in finite time
    if np.any(np.isnan(F_values)) or np.any(np.isinf(F_values)):
        print("WARNING: NaN or Inf detected in field evolution.")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())