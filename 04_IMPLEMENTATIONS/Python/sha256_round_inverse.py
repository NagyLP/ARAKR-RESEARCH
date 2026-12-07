"""Reversible SHA-256 round research implementation.

Only a round with fixed W and K is inverted. This module does not invert an
unknown message, a digest, or the complete feed-forward compression function.
"""
from __future__ import annotations

import struct
from typing import Sequence

from sha02_genesis_reference import SHA256_IV, SHA256_K

MASK32 = 0xFFFFFFFF
WORD_COUNT = 8
ROUND_COUNT = 64


def _word(value: int, name: str) -> int:
    if type(value) is not int:
        raise TypeError(f"{name} must be an int (bool is not accepted)")
    if not 0 <= value <= MASK32:
        raise ValueError(f"{name} must be in [0, 0xFFFFFFFF]")
    return value


def _state(values: Sequence[int], name: str = "state") -> tuple[int, ...]:
    if isinstance(values, (str, bytes, bytearray)):
        raise TypeError(f"{name} must be a sequence of eight 32-bit integers")
    try:
        result = tuple(values)
    except TypeError as exc:
        raise TypeError(f"{name} must be an iterable of eight 32-bit integers") from exc
    if len(result) != WORD_COUNT:
        raise ValueError(f"{name} must contain exactly eight words")
    return tuple(_word(value, f"{name}[{i}]") for i, value in enumerate(result))


def _rotr(value: int, amount: int) -> int:
    return ((value >> amount) | (value << (32 - amount))) & MASK32


def _big_sigma0(x: int) -> int:
    return _rotr(x, 2) ^ _rotr(x, 13) ^ _rotr(x, 22)


def _big_sigma1(x: int) -> int:
    return _rotr(x, 6) ^ _rotr(x, 11) ^ _rotr(x, 25)


def _choose(x: int, y: int, z: int) -> int:
    return (x & y) ^ ((~x) & z)


def _majority(x: int, y: int, z: int) -> int:
    return (x & y) ^ (x & z) ^ (y & z)


def round_terms(state: Sequence[int], word: int, constant: int) -> tuple[int, int]:
    """Return FIPS 180-4 T1 and T2 for one fixed round input."""
    a, b, c, _d, e, f, g, h = _state(state)
    word = _word(word, "word")
    constant = _word(constant, "constant")
    t1 = (h + _big_sigma1(e) + _choose(e, f, g) + constant + word) & MASK32
    t2 = (_big_sigma0(a) + _majority(a, b, c)) & MASK32
    return t1, t2


def forward_round(state: Sequence[int], word: int, constant: int) -> tuple[int, ...]:
    """Apply one SHA-256 round with fixed 32-bit W and K."""
    a, b, c, d, e, f, g, h = _state(state)
    t1, t2 = round_terms((a, b, c, d, e, f, g, h), word, constant)
    return (
        (t1 + t2) & MASK32, a, b, c,
        (d + t1) & MASK32, e, f, g,
    )


def inverse_round(
    output_state: Sequence[int], word: int, constant: int
) -> tuple[int, ...]:
    """Invert one SHA-256 round; W and K must be the same fixed words."""
    ap, bp, cp, dp, ep, fp, gp, hp = _state(output_state, "output_state")
    word = _word(word, "word")
    constant = _word(constant, "constant")
    a, b, c = bp, cp, dp
    e, f, g = fp, gp, hp
    t2 = (_big_sigma0(a) + _majority(a, b, c)) & MASK32
    t1 = (ap - t2) & MASK32
    d = (ep - t1) & MASK32
    h = (t1 - _big_sigma1(e) - _choose(e, f, g) - constant - word) & MASK32
    return (a, b, c, d, e, f, g, h)


def forward_schedule(
    initial_state: Sequence[int],
    words: Sequence[int],
    constants: Sequence[int] = SHA256_K,
) -> tuple[int, ...]:
    """Apply all 64 rounds in forward order for a fixed W/K schedule."""
    state = _state(initial_state, "initial_state")
    w = tuple(_word(v, f"words[{i}]") for i, v in enumerate(words))
    k = tuple(_word(v, f"constants[{i}]") for i, v in enumerate(constants))
    if len(w) != ROUND_COUNT or len(k) != ROUND_COUNT:
        raise ValueError("A SHA-256 schedule must contain exactly 64 W and 64 K words")
    for word, constant in zip(w, k):
        state = forward_round(state, word, constant)
    return state


def inverse_schedule(
    final_working_state: Sequence[int],
    words: Sequence[int],
    constants: Sequence[int] = SHA256_K,
) -> tuple[int, ...]:
    """Invert a fixed 64-round schedule in reverse round order."""
    state = _state(final_working_state, "final_working_state")
    w = tuple(_word(v, f"words[{i}]") for i, v in enumerate(words))
    k = tuple(_word(v, f"constants[{i}]") for i, v in enumerate(constants))
    if len(w) != ROUND_COUNT or len(k) != ROUND_COUNT:
        raise ValueError("A SHA-256 schedule must contain exactly 64 W and 64 K words")
    for word, constant in reversed(tuple(zip(w, k))):
        state = inverse_round(state, word, constant)
    return state


def message_schedule_words(block: bytes) -> tuple[int, ...]:
    """Expand one 64-byte SHA-256 block into W[0]..W[63]."""
    if not isinstance(block, bytes):
        raise TypeError("block must be bytes")
    if len(block) != 64:
        raise ValueError("SHA-256 compression block must be exactly 64 bytes")
    words = list(struct.unpack(">16I", block))
    for index in range(16, 64):
        x = words[index - 15]
        sigma0 = _rotr(x, 7) ^ _rotr(x, 18) ^ (x >> 3)
        y = words[index - 2]
        sigma1 = _rotr(y, 17) ^ _rotr(y, 19) ^ (y >> 10)
        words.append(
            (words[index - 16] + sigma0 + words[index - 7] + sigma1) & MASK32
        )
    if len(words) != ROUND_COUNT:
        raise AssertionError("Internal message schedule length is not 64")
    return tuple(words)


def sha256_compress(initial_state: Sequence[int], block: bytes) -> tuple[int, ...]:
    """Apply one full SHA-256 compression block, including feed-forward."""
    initial = _state(initial_state, "initial_state")
    working = forward_schedule(initial, message_schedule_words(block), SHA256_K)
    return tuple((left + right) & MASK32 for left, right in zip(initial, working))


def sha256_digest(message: bytes) -> bytes:
    """Compute SHA-256 using this research compression implementation."""
    if not isinstance(message, bytes):
        raise TypeError("message must be bytes")
    bit_length = len(message) * 8
    if bit_length >= (1 << 64):
        raise ValueError("SHA-256 message length must be less than 2^64 bits")
    padded = bytearray(message)
    padded.append(0x80)
    while len(padded) % 64 != 56:
        padded.append(0)
    padded.extend(bit_length.to_bytes(8, "big"))
    state = tuple(SHA256_IV)
    for offset in range(0, len(padded), 64):
        state = sha256_compress(state, bytes(padded[offset:offset + 64]))
    return struct.pack(">8I", *state)
