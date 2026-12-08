"""Regression tests for gi_dimensional_probe (NORMALIZED_VARIANT_R1).

ID: ARAKR-GI-DIM-PROBE-R1. Runnable from repo root:
pytest 05_VALIDATION/test_gi_dimensional_probe.py
"""
import pathlib
import sys

import numpy as np
import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "04_IMPLEMENTATIONS" / "Python"))
import gi_dimensional_probe as gp


def test_weights_sum_to_one():
    assert abs(sum(gp.WEIGHTS) - 1.0) < 1e-12


@pytest.mark.parametrize("h", [-0.1, 1.1])
def test_h_stability_domain_enforced(h):
    with pytest.raises(gp.ParameterError):
        gp.Params(H_stability=h).validate()


@pytest.mark.parametrize("kw", [{"K0": 0.0}, {"T0": -1.0}, {"eps1": 0.0}, {"eps1": 1.5}])
def test_invalid_reference_scales_and_gains(kw):
    with pytest.raises(gp.ParameterError):
        gp.Params(**kw).validate()


def test_short_run_finite():
    r = gp.simulate(60, seed=42)
    assert r["status"] == "ok"
    assert all(np.isfinite(v) for v in r["final"].values())


def test_simultaneous_first_step_values():
    p = gp.Params()
    (E, I, D, L), aux = gp.step((1.0, 1.0, 1.0, 0.0), O=0.5, gamma=1.0, p=p)
    assert aux["K"] == pytest.approx(1.0)
    assert aux["M"] == pytest.approx(1.0)
    assert E == pytest.approx(0.7)   # 1 + 0.3*(0/1 - 1)
    assert I == pytest.approx(1.2)   # 1 + 0.2*1
    assert D == pytest.approx(1.0)   # 1 + 0.1*(0/1)*0.7
    assert L == pytest.approx(0.5)   # 0 + 1*1*0.5


def test_t0_scaling_convention():
    p = gp.Params(T0=2.0)
    (E, I, D, L), _ = gp.step((1.0, 1.0, 1.0, 2.0), O=0.5, gamma=1.0, p=p)
    assert E == pytest.approx(1.0)    # target L/T0 = 1
    assert D == pytest.approx(1.07)   # 1 + 0.1*(2/2)*0.7
    assert L == pytest.approx(3.0)    # 2 + 2*1*0.5


def test_gamma_is_output_only():
    a = gp.simulate(200, p=gp.Params(gamma_low=0.5, gamma_high=0.5), seed=7)
    b = gp.simulate(200, p=gp.Params(gamma_low=1.4, gamma_high=1.4), seed=7)
    assert a["final"] == b["final"]


def test_domain_guard_rejects_nonpositive_base():
    with pytest.raises(gp.DomainError):
        gp.step((-3.0, 1.0, -3.0, 0.0), O=0.5, gamma=0.7, p=gp.Params())


def test_positivity_preserved_for_nonnegative_shocks():
    r = gp.simulate(120, seed=3, O_low=0.0, O_high=1.0)
    assert r["status"] == "ok"
    assert all(v > 0 for v in r["final"].values())


def test_long_run_overflow_is_detected_not_silent():
    r = gp.simulate(6000, seed=42)
    assert r["status"] == "overflow"
    assert 1500 < r["step"] < 4500  # illustrative horizon; consistent with rho(A) > 1 audits
