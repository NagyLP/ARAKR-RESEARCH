"""Exact scalar linear congruence solver over Z/(2**n Z).

This module does not approximate SHA-256 Boolean or rotation operations.
It is limited to scalar modular-linear subproblems and branch counting.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator


@dataclass(frozen=True)
class ScalarCongruenceSolution:
    modulus_bits: int
    coefficient: int
    rhs: int
    solvable: bool
    valuation: int
    base_solution: int | None
    period: int | None
    solution_count: int

    def contains(self, candidate: int) -> bool:
        if not self.solvable:
            return False
        modulus = 1 << self.modulus_bits
        return ((self.coefficient * int(candidate) - self.rhs) % modulus) == 0

    def iter_solutions(self) -> Iterator[int]:
        if not self.solvable:
            return
        assert self.base_solution is not None
        assert self.period is not None
        for k in range(self.solution_count):
            yield self.base_solution + k * self.period


def valuation_2(value: int, modulus_bits: int = 32) -> int:
    """Return min(v_2(value), modulus_bits) using the residue class."""
    if type(modulus_bits) is not int or not 1 <= modulus_bits <= 256:
        raise ValueError("modulus_bits must be an integer in [1, 256]")
    modulus = 1 << modulus_bits
    residue = int(value) % modulus
    if residue == 0:
        return modulus_bits
    return (residue & -residue).bit_length() - 1


def solve_scalar_congruence(
    coefficient: int,
    rhs: int,
    modulus_bits: int = 32,
) -> ScalarCongruenceSolution:
    """Solve coefficient*x = rhs mod 2**modulus_bits exactly.

    If solvable, the solution set is base_solution + k*period, where
    0 <= k < solution_count and all values are canonical residues.
    """
    if type(modulus_bits) is not int or not 1 <= modulus_bits <= 256:
        raise ValueError("modulus_bits must be an integer in [1, 256]")
    modulus = 1 << modulus_bits
    a = int(coefficient) % modulus
    b = int(rhs) % modulus
    v = valuation_2(a, modulus_bits)

    if v == modulus_bits:
        if b != 0:
            return ScalarCongruenceSolution(
                modulus_bits, a, b, False, v, None, None, 0
            )
        return ScalarCongruenceSolution(
            modulus_bits, a, b, True, v, 0, 1, modulus
        )

    divisor = 1 << v
    if b % divisor:
        return ScalarCongruenceSolution(
            modulus_bits, a, b, False, v, None, None, 0
        )

    reduced_bits = modulus_bits - v
    reduced_modulus = 1 << reduced_bits
    odd_unit = (a // divisor) % reduced_modulus
    reduced_rhs = (b // divisor) % reduced_modulus
    # odd_unit is invertible modulo a power of two.
    inverse = pow(odd_unit, -1, reduced_modulus)
    base = (reduced_rhs * inverse) % reduced_modulus
    count = divisor
    return ScalarCongruenceSolution(
        modulus_bits, a, b, True, v, base, reduced_modulus, count
    )


def solve_diagonal_system(
    diagonal_valuations: tuple[int, ...],
    transformed_rhs: tuple[int, ...],
    column_count: int,
    modulus_bits: int = 32,
) -> tuple[bool, int]:
    """Return solvability and kernel cardinality for a Smith-diagonal system.

    Each listed pivot is 2**v with 0 <= v < modulus_bits. Rows after the
    listed pivots are zero rows and require a zero transformed RHS.
    Unused columns are free. This consumes a diagonal form; it does not
    compute the Smith reduction of a general matrix.
    """
    if len(transformed_rhs) < len(diagonal_valuations):
        raise ValueError("transformed_rhs must include every pivot row")
    if type(column_count) is not int or column_count < len(diagonal_valuations):
        raise ValueError("column_count must be >= number of nonzero pivots")
    if type(modulus_bits) is not int or not 1 <= modulus_bits <= 256:
        raise ValueError("modulus_bits must be in [1, 256]")
    n = modulus_bits
    if any(type(v) is not int or not 0 <= v < n for v in diagonal_valuations):
        raise ValueError("each nonzero pivot valuation must be in [0, modulus_bits)")
    modulus = 1 << n
    for v, rhs in zip(diagonal_valuations, transformed_rhs):
        if (int(rhs) % modulus) % (1 << v):
            return False, 0
    if any(int(rhs) % modulus for rhs in transformed_rhs[len(diagonal_valuations):]):
        return False, 0
    kernel_exponent = sum(diagonal_valuations) + n * (
        column_count - len(diagonal_valuations)
    )
    return True, 1 << kernel_exponent
