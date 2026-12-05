"""Synthetic branch probes for the transcribed MASTER-R1 GI recurrences.

These helpers do not implement a complete GI model: Luck, R_macro, and H9 are
supplied as inputs because their complete definitions/dependencies are not yet
specified. They exist to test conditional algebraic properties only.
"""
from __future__ import annotations


def step_e(e: float, luck: float, epsilon1: float) -> float:
    return e + epsilon1 * (luck - e)


def step_i(i: float, r_macro: float, epsilon2: float) -> float:
    return i + epsilon2 * r_macro


def step_d(d: float, luck: float, h9: float, epsilon3: float) -> float:
    return d + epsilon3 * luck * h9


def iterate_e_constant_target(initial: float, target: float, epsilon1: float, steps: int) -> list[float]:
    if steps < 0:
        raise ValueError("steps must be non-negative")
    values = [float(initial)]
    for _ in range(steps):
        values.append(step_e(values[-1], target, epsilon1))
    return values


def iterate_i_constant_input(initial: float, r_macro: float, epsilon2: float, steps: int) -> list[float]:
    if steps < 0:
        raise ValueError("steps must be non-negative")
    values = [float(initial)]
    for _ in range(steps):
        values.append(step_i(values[-1], r_macro, epsilon2))
    return values


def iterate_i_macro_feedback(
    initial: float,
    e_inputs: list[float],
    d_inputs: list[float],
    alpha: float,
    beta: float,
    delta: float,
    epsilon2: float,
) -> list[float]:
    """Iterate the I branch with same-step R_macro feedback.

    At each step t, R_macro(t) is evaluated from E_t, the current I_t,
    and D_t before I_(t+1) is computed. Sign/range assumptions are
    intentionally left to the caller; this is a recurrence probe, not
    a parameter-domain validator.
    """
    if len(e_inputs) != len(d_inputs):
        raise ValueError("e_inputs and d_inputs must have equal lengths")

    values = [float(initial)]
    for e_t, d_t in zip(e_inputs, d_inputs, strict=True):
        current_i = values[-1]
        r_macro = alpha * e_t + beta * current_i + delta * d_t
        values.append(step_i(current_i, r_macro, epsilon2))
    return values


def iterate_d_constant_product(initial: float, luck: float, h9: float, epsilon3: float, steps: int) -> list[float]:
    if steps < 0:
        raise ValueError("steps must be non-negative")
    values = [float(initial)]
    for _ in range(steps):
        values.append(step_d(values[-1], luck, h9, epsilon3))
    return values
