"""
Unit tests for scalar_tensor_probe.py.
Classification: EXECUTED_TEST (pending CI run)
"""
import numpy as np
import pytest

from scalar_tensor_probe import (
    evolve_field,
    landau_noise,
    potential_derivative,
    curvature_analogy,
)


def test_potential_derivative_at_zero():
    assert potential_derivative(0.0, m2=0.5, lam=0.1) == 0.0


def test_potential_derivative_quadratic():
    # V'(F) = m^2 * F + lam * F^3
    # At F=2, m2=1, lam=0: V'(2) = 1 * 2 = 2
    assert potential_derivative(2.0, m2=1.0, lam=0.0) == 2.0


def test_curvature_analogy_linear():
    assert curvature_analogy(1.0, k=1.0) == -1.0
    assert curvature_analogy(0.0, k=1.0) == 0.0


def test_landau_noise_is_finite():
    rng = np.random.default_rng(42)
    samples = [landau_noise(0.1, rng) for _ in range(1000)]
    # Landau noise can produce large values but should be finite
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