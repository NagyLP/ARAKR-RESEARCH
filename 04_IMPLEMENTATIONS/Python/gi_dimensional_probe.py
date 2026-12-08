"""ARAKR GI dimensional probe - NORMALIZED_VARIANT_R1.

Experiment ID: ARAKR-GI-DIM-PROBE-R1
Baseline: ARAKR-PROP-DIM-001 (Kapitany approval 2026-12-08);
          01_GI_MATHEMATICS/GI_STATE_SPACE_DIMENSION_AUDIT_R1.md (3.2/3.5/3.7)
Scope: candidate operationalization, NOT the original GI specification.
Evidence: EXECUTED_TEST only when run output is recorded.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

import numpy as np

WEIGHTS = (0.42, 0.31, 0.27)  # SOURCE_FACT: K weights from MASTER-R1 (sum = 1)


class ParameterError(ValueError):
    """Parameter outside the approved domain."""


class DomainError(ValueError):
    """State left the admissible domain (K > 0 required for real exponents)."""


@dataclass(frozen=True)
class Params:
    eps1: float = 0.3
    eps2: float = 0.2
    eps3: float = 0.1            # dimensionless gain on Luck/T0 (R1.1 refinement)
    alpha: float = 0.5
    beta: float = 0.3
    delta: float = 0.2
    H_stability: float = 0.7     # approved domain [0, 1]
    K0: float = 1.0              # reference scale, unit of K
    T0: float = 1.0              # time convention: 1 month per step
    gamma_low: float = 0.5       # illustrative exogenous gamma; NOT recovered source
    gamma_high: float = 1.5

    def validate(self):
        if not 0.0 <= self.H_stability <= 1.0:
            raise ParameterError("H_stability must be in [0, 1]")
        if self.K0 <= 0.0 or self.T0 <= 0.0:
            raise ParameterError("K0 and T0 must be strictly positive")
        if not 0.0 < self.eps1 <= 1.0:
            raise ParameterError("eps1 must be in (0, 1]")
        if self.eps2 < 0.0 or self.eps3 < 0.0:
            raise ParameterError("eps2, eps3 must be non-negative")
        if min(self.alpha, self.beta, self.delta) < 0.0:
            raise ParameterError("alpha, beta, delta must be non-negative")
        if not 0.0 < self.gamma_low <= self.gamma_high:
            raise ParameterError("invalid gamma range")


def capital(E, I, D):
    return WEIGHTS[0] * E + WEIGHTS[1] * I + WEIGHTS[2] * D


def step(state, O, gamma, p):
    """One simultaneous (Jacobi) update; all RHS values read from the old state."""
    E, I, D, L = state
    K = capital(E, I, D)
    if not np.isfinite(K) or K <= 0.0:
        raise DomainError("K=%r: power-law base must be finite and > 0" % (K,))
    R = np.power(K / p.K0, gamma)                 # dimensionless base (Fix 1)
    M = p.alpha * E + p.beta * I + p.delta * D
    E2 = E + p.eps1 * (L / p.T0 - E)              # Fix 2: Luck/T0 matches [E]
    I2 = I + p.eps2 * M
    D2 = D + p.eps3 * (L / p.T0) * p.H_stability  # R1.1: dimensionless eps3
    L2 = L + p.T0 * M * O                         # forward-Euler accumulator, dt = T0
    return (E2, I2, D2, L2), {"K": K, "R": R, "M": M}


def simulate(steps, p=None, seed=42, O_low=0.0, O_high=1.0, initial=(1.0, 1.0, 1.0)):
    p = p if p is not None else Params()
    p.validate()
    rng = np.random.default_rng(seed)
    E, I, D = (np.float64(x) for x in initial)
    L = np.float64(0.0)                           # L(0) = 0 convention
    with np.errstate(over="ignore", invalid="ignore"):
        for t in range(steps):
            gamma = np.float64(rng.uniform(p.gamma_low, p.gamma_high))
            O = np.float64(rng.uniform(O_low, O_high))
            try:
                (E, I, D, L), aux = step((E, I, D, L), O, gamma, p)
            except DomainError as exc:
                return {"status": "domain_violation", "step": t, "detail": str(exc)}
            vals = np.array([E, I, D, L, aux["R"], aux["M"]])
            if not np.all(np.isfinite(vals)):
                return {"status": "overflow", "step": t}
    return {"status": "ok", "steps": steps,
            "final": {"E": float(E), "I": float(I), "D": float(D), "Luck": float(L)}}


def main():
    ap = argparse.ArgumentParser(description="GI NORMALIZED_VARIANT_R1 dimensional probe")
    ap.add_argument("--steps", type=int, default=60)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--o-low", type=float, default=0.0)
    ap.add_argument("--o-high", type=float, default=1.0)
    args = ap.parse_args()
    result = simulate(args.steps, seed=args.seed, O_low=args.o_low, O_high=args.o_high)
    print(json.dumps(result, indent=2))
    raise SystemExit({"ok": 0, "domain_violation": 2, "overflow": 3}[result["status"]])


if __name__ == "__main__":
    main()
