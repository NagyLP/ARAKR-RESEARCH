"""
Regression tests for scalar_tensor_probe.py (R2, action-derived sign convention).

Issue #67 evidence is PRESERVED, not deleted: the R1 runaway stays reproducible
through convention="legacy_r1" and is asserted below. No test is skipped,
weakened or clipped, and no assertion is relaxed to obtain a green run.

Run: PYTHONPATH=04_IMPLEMENTATIONS/Python pytest -q 05_VALIDATION/test_scalar_tensor_probe.py
"""
import numpy as np
import pytest

from scalar_tensor_probe import (
    evolve_field,
    evolve_field_full,
    landau_noise,
    potential_derivative,
    curvature_analogy,
    effective_potential,
    deterministic_acceleration,
    energy,
)

BASE = dict(F0=1.0, dF0=0.0, xi=0.5, steps=500, dt=0.01,
            noise_scale=0.01, m2=0.1, lam=0.01, seed=123)


# --- original R1 tests, unchanged in substance -------------------------------

def test_potential_derivative_at_zero():
    assert potential_derivative(0.0, m2=0.5, lam=0.1) == 0.0


def test_potential_derivative_quadratic():
    assert potential_derivative(2.0, m2=1.0, lam=0.0) == 2.0


def test_curvature_analogy_linear():
    assert curvature_analogy(1.0, k=1.0) == -1.0
    assert curvature_analogy(0.0, k=1.0) == 0.0


def test_landau_noise_is_finite():
    rng = np.random.default_rng(42)
    samples = [landau_noise(0.1, rng) for _ in range(1000)]
    assert all(np.isfinite(s) for s in samples)


def test_evolve_field_deterministic_with_seed():
    t1, F1 = evolve_field(1.0, 0.0, xi=0.5, steps=100, dt=0.01,
                          noise_scale=0.01, m2=0.1, lam=0.01, seed=42)
    t2, F2 = evolve_field(1.0, 0.0, xi=0.5, steps=100, dt=0.01,
                          noise_scale=0.01, m2=0.1, lam=0.01, seed=42)
    np.testing.assert_array_equal(F1, F2)


def test_evolve_field_no_nan_or_inf():
    _, F_values = evolve_field(1.0, 0.0, xi=0.5, steps=500, dt=0.01,
                               noise_scale=0.01, m2=0.1, lam=0.01, seed=123)
    assert np.all(np.isfinite(F_values))


def test_evolve_field_shape():
    steps = 250
    times, F_values = evolve_field(1.0, 0.0, xi=0.5, steps=steps, dt=0.01,
                                   noise_scale=0.01, m2=0.1, lam=0.01, seed=1)
    assert times.shape == (steps,)
    assert F_values.shape == (steps,)


# --- R2: sign derivation ------------------------------------------------------

def test_acceleration_matches_action_derivation():
    # F_ddot(F=1) = -(m2*F + lam*F^3) - kappa*k*F^2 = -(0.11) - (0.5) = -0.61
    a = deterministic_acceleration(1.0, m2=0.1, lam=0.01, kappa=0.5)
    assert a == pytest.approx(-0.61, abs=1e-12)


def test_legacy_acceleration_is_exact_opposite():
    for F in (-3.0, -0.5, 0.0, 1.0, 2.5):
        a_new = deterministic_acceleration(F, 0.1, 0.01, 0.5, convention="action_r2")
        a_old = deterministic_acceleration(F, 0.1, 0.01, 0.5, convention="legacy_r1")
        assert a_new == -a_old


def test_coupling_proxy_tilts_and_does_not_restore():
    # kappa*R*F = -kappa*k*F^2 is negative for BOTH signs of F: a tilt, not a restoring force
    for F in (2.0, -2.0):
        coupling = 0.5 * curvature_analogy(F) * F
        assert coupling == pytest.approx(-2.0)
        assert coupling < 0.0


# --- R2: archived Issue #67 evidence stays reproducible ----------------------

def test_legacy_r1_reproduces_issue67_runaway():
    _, F = evolve_field(**BASE, convention="legacy_r1", integrator="euler")
    assert not np.all(np.isfinite(F))
    first = int(np.where(~np.isfinite(F))[0][0])
    assert 375 <= first <= 395          # observed 383 on x86_64 / NumPy 2.x
    np.testing.assert_allclose(F[:6], [1.0, 1.0, 1.00006165, 1.00017843,
                                       1.00035502, 1.00059110], rtol=1e-7)


def test_action_euler_reproduces_audit_reference_trajectory():
    # SCALAR_TENSOR_VARIATION_AUDIT_R1.md Section 7.2: F_min ~ -2.75720
    _, F = evolve_field(**BASE, convention="action_r2", integrator="euler")
    assert np.all(np.isfinite(F))
    assert float(F.min()) == pytest.approx(-2.75720, abs=1e-4)
    assert float(F.max()) == pytest.approx(1.0, abs=1e-12)


# --- R2: integrator quality ---------------------------------------------------

def test_verlet_energy_conservation_without_noise():
    p = dict(BASE); p["noise_scale"] = 0.0
    out = evolve_field_full(**p)
    E = energy(out["F"], out["dF"], 0.1, 0.01, 0.5)
    drift = float(E.max() - E.min())
    assert drift < 1e-3
    # audit reference range at dt = 0.01
    assert float(E.min()) == pytest.approx(0.2191634, abs=1e-6)
    assert float(E.max()) == pytest.approx(0.2194366, abs=1e-6)


def test_verlet_energy_drift_is_second_order():
    p = dict(BASE); p["noise_scale"] = 0.0
    q = dict(p); q["dt"] = 0.005; q["steps"] = 1000
    run1 = evolve_field_full(**p)
    run2 = evolve_field_full(**q)
    E1 = energy(run1["F"], run1["dF"], 0.1, 0.01, 0.5)
    E2 = energy(run2["F"], run2["dF"], 0.1, 0.01, 0.5)
    d1 = float(E1.max() - E1.min())
    d2 = float(E2.max() - E2.min())
    assert d2 < d1 / 3.0                # second-order: expected factor ~4


def test_effective_potential_is_confining():
    assert effective_potential(1000.0, 0.1, 0.01, 0.5) > 1e6
    assert effective_potential(-1000.0, 0.1, 0.01, 0.5) > 1e6
    assert effective_potential(0.0, 0.1, 0.01, 0.5) == 0.0


# --- R2: API, conventions, and no silent repair -------------------------------

def test_kappa_and_xi_alias_are_equivalent():
    a = evolve_field(**BASE)[1]
    p = dict(BASE); del p["xi"]
    b = evolve_field(**p, kappa=0.5)[1]
    np.testing.assert_array_equal(a, b)


def test_passing_both_kappa_and_xi_raises():
    with pytest.raises(ValueError):
        evolve_field(**BASE, kappa=0.5)


@pytest.mark.parametrize("kw", [{"convention": "bogus"}, {"integrator": "bogus"}])
def test_unknown_convention_or_integrator_raises(kw):
    with pytest.raises(ValueError):
        evolve_field(**BASE, **kw)


def test_no_clipping_of_large_states():
    _, F = evolve_field(0.0, 1e12, xi=0.5, steps=2, dt=0.01,
                        noise_scale=0.0, m2=0.1, lam=0.01, seed=0)
    assert F[1] == pytest.approx(1e10, rel=1e-12)   # exact free drift, no clamp


def test_cauchy_proxy_is_symmetric_and_heavy_tailed():
    rng = np.random.default_rng(2026)
    s = np.array([landau_noise(1.0, rng) for _ in range(20000)])
    assert abs(np.mean(s > 0) - 0.5) < 0.02          # symmetric: NOT a skew Landau law
    assert abs(np.mean(np.abs(s) > 1.0) - 0.5) < 0.02  # Cauchy: P(|X|>scale) = 1/2
    assert np.max(np.abs(s)) > 100.0                 # heavy tail present


# --- R2: honest limits of the corrected model --------------------------------

def test_long_run_stays_finite_but_explores_the_tilted_well():
    _, F = evolve_field(1.0, 0.0, xi=0.5, steps=1000, dt=0.01,
                        noise_scale=0.01, m2=0.1, lam=0.01, seed=123)
    assert np.all(np.isfinite(F))
    assert float(F.min()) < -10.0    # confinement by the quartic, NOT small oscillation


@pytest.mark.parametrize("seed", range(25))
def test_seed_sweep_remains_finite(seed):
    _, F = evolve_field(1.0, 0.0, xi=0.5, steps=500, dt=0.01,
                        noise_scale=0.01, m2=0.1, lam=0.01, seed=seed)
    assert np.all(np.isfinite(F))

