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


def iterate_d_constant_product(initial: float, luck: float, h9: float, epsilon3: float, steps: int) -> list[float]:
    if steps < 0:
        raise ValueError("steps must be non-negative")
    values = [float(initial)]
    for _ in range(steps):
        values.append(step_d(values[-1], luck, h9, epsilon3))
    return values
