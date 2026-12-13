"""Finite-difference structure analysis for fixed-schedule SHA-256 maps.

SHA-256 is a finite bit-vector map, not a differentiable real map. These
routines compute exact XOR/Boolean and modular finite differences. Local
influence is a diagnostic and does not establish global injectivity.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Sequence
from cl007_differential import boolean_derivative, modular_difference, xor_difference
from cl007_multirc_probe import MASK, compress_r, forward_r

BitPosition = tuple[int, int]

@dataclass(frozen=True)
class InfluenceRow:
    input_position: BitPosition
    output_delta_words: tuple[int, ...]
    affected_output_bits: tuple[tuple[int, int], ...]

@dataclass(frozen=True)
class PairDifference:
    modular: tuple[int, ...]
    xor: tuple[int, ...]

def _validate_positions(positions: Sequence[BitPosition], *, max_count: int = 8) -> tuple[BitPosition, ...]:
    values = tuple(positions)
    if not values:
        raise ValueError("at least one bit position is required")
    if type(max_count) is not int or max_count < 1:
        raise ValueError("max_count must be a positive integer")
    if len(values) > max_count:
        raise ValueError(f"at most {max_count} bit positions are allowed")
    if len(set(values)) != len(values):
        raise ValueError("bit positions must be unique")
    for item in values:
        if (not isinstance(item, tuple) or len(item) != 2 or
            type(item[0]) is not int or type(item[1]) is not int or
            not 0 <= item[0] < 8 or not 0 <= item[1] < 32):
            raise ValueError("each bit position must be (word_index 0..7, bit_index 0..31)")
    return values

def higher_order_boolean_derivative(state: Sequence[int], positions: Sequence[BitPosition],
                                    schedule: Sequence[int], rounds: int, *,
                                    include_feedforward: bool = True) -> tuple[int, ...]:
    """XOR F(H xor subset) over all subsets of the selected input bits."""
    source = tuple(state)
    if len(source) != 8 or any(type(word) is not int for word in source):
        raise ValueError("state must contain exactly eight integer words")
    source = tuple(word & MASK for word in source)
    selected = _validate_positions(positions)
    if type(include_feedforward) is not bool:
        raise TypeError("include_feedforward must be bool")
    words = tuple(schedule)
    if len(words) < rounds:
        raise ValueError("schedule must contain at least rounds words")
    accumulator = [0] * 8
    for subset in range(1 << len(selected)):
        perturbed = list(source)
        for index, (word_index, bit_index) in enumerate(selected):
            if subset & (1 << index):
                perturbed[word_index] ^= 1 << bit_index
        output = compress_r(perturbed, words, rounds) if include_feedforward else forward_r(perturbed, words, rounds)
        for index in range(8):
            accumulator[index] ^= output[index]
    return tuple(accumulator)

def one_bit_influence_profile(state: Sequence[int], schedule: Sequence[int], rounds: int,
                              positions: Sequence[BitPosition] | None = None, *,
                              include_feedforward: bool = True) -> tuple[InfluenceRow, ...]:
    """Return sparse rows of the 256x256 one-bit Boolean influence matrix."""
    source = tuple(state)
    if len(source) != 8 or any(type(word) is not int for word in source):
        raise ValueError("state must contain exactly eight integer words")
    source = tuple(word & MASK for word in source)
    selected = tuple(positions) if positions is not None else tuple(
        (word, bit) for word in range(8) for bit in range(32))
    selected = _validate_positions(selected, max_count=256)
    rows = []
    for word_index, bit_index in selected:
        delta = boolean_derivative(source, word_index, bit_index, schedule, rounds,
                                   include_feedforward=include_feedforward)
        affected = tuple((out_word, out_bit)
            for out_word, changed_word in enumerate(delta)
            for out_bit in range(32) if changed_word & (1 << out_bit))
        rows.append(InfluenceRow((word_index, bit_index), delta, affected))
    return tuple(rows)

def compare_pair_differences(left_state: Sequence[int], right_state: Sequence[int],
                             schedule: Sequence[int], rounds: int) -> PairDifference:
    left = compress_r(left_state, schedule, rounds)
    right = compress_r(right_state, schedule, rounds)
    return PairDifference(modular_difference(left, right), xor_difference(left, right))
