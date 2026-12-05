"""Small, transparent Keccak-f[1600] reference for ARAKR validation.

This is research/test code, not constant-time and not production cryptography.
Implements SHAKE256 and the fixed-length TupleHash256 interface from NIST SP 800-185.
"""
from __future__ import annotations

from collections.abc import Iterable

_MASK64 = (1 << 64) - 1
_RATE_SHAKE256 = 136  # 1088-bit rate
_ROUND_CONSTANTS = (
    0x0000000000000001, 0x0000000000008082,
    0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001,
    0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088,
    0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B,
    0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080,
    0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080,
    0x0000000080000001, 0x8000000080008008,
)
# Indexed by x + 5*y.
_RHO_OFFSETS = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)


def _rol64(value: int, shift: int) -> int:
    if shift == 0:
        return value & _MASK64
    return ((value << shift) | (value >> (64 - shift))) & _MASK64


def _keccak_f1600(state: list[int]) -> None:
    """Apply the 24-round Keccak-f[1600] permutation in-place."""
    if len(state) != 25:
        raise ValueError("Keccak-f[1600] state must contain 25 lanes")

    for rc in _ROUND_CONSTANTS:
        # Theta
        c = [state[x] ^ state[x + 5] ^ state[x + 10] ^ state[x + 15] ^ state[x + 20]
             for x in range(5)]
        d = [c[(x - 1) % 5] ^ _rol64(c[(x + 1) % 5], 1) for x in range(5)]
        for y in range(5):
            for x in range(5):
                state[x + 5 * y] ^= d[x]

        # Rho and Pi
        b = [0] * 25
        for y in range(5):
            for x in range(5):
                destination = y + 5 * ((2 * x + 3 * y) % 5)
                b[destination] = _rol64(state[x + 5 * y], _RHO_OFFSETS[x + 5 * y])

        # Chi
        for y in range(5):
            row = 5 * y
            for x in range(5):
                state[row + x] = b[row + x] ^ ((~b[row + ((x + 1) % 5)]) & b[row + ((x + 2) % 5)])
                state[row + x] &= _MASK64

        # Iota
        state[0] ^= rc


def _sponge(data: bytes, output_bytes: int, *, suffix: int, rate: int = _RATE_SHAKE256) -> bytes:
    """Byte-oriented sponge; suffix is the domain-separation suffix byte."""
    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")
    if isinstance(output_bytes, bool) or not isinstance(output_bytes, int) or output_bytes < 0:
        raise ValueError("output_bytes must be a non-negative integer")
    if isinstance(rate, bool) or not isinstance(rate, int) or rate <= 0 or rate % 8:
        raise ValueError("rate must be a positive multiple of 8 bytes")

    padded = bytearray(data)
    padded.append(suffix)
    padded.extend(b"\x00" * ((rate - (len(padded) % rate)) % rate))
    padded[-1] ^= 0x80

    state = [0] * 25
    lane_count = rate // 8
    for offset in range(0, len(padded), rate):
        block = padded[offset:offset + rate]
        for lane in range(lane_count):
            word = int.from_bytes(block[lane * 8:(lane + 1) * 8], "little")
            state[lane] ^= word
        _keccak_f1600(state)

    result = bytearray()
    while len(result) < output_bytes:
        for lane in range(lane_count):
            result.extend(state[lane].to_bytes(8, "little"))
        if len(result) < output_bytes:
            _keccak_f1600(state)
    return bytes(result[:output_bytes])


def shake256(data: bytes, output_bytes: int) -> bytes:
    """SHAKE256 XOF (NIST FIPS 202), returning output_bytes bytes."""
    return _sponge(data, output_bytes, suffix=0x1F)


def left_encode(value: int) -> bytes:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0 or value >= (1 << 2040):
        raise ValueError("value must satisfy 0 <= value < 2^2040")
    n = max(1, (value.bit_length() + 7) // 8)
    return bytes([n]) + value.to_bytes(n, "big")


def right_encode(value: int) -> bytes:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0 or value >= (1 << 2040):
        raise ValueError("value must satisfy 0 <= value < 2^2040")
    n = max(1, (value.bit_length() + 7) // 8)
    return value.to_bytes(n, "big") + bytes([n])


def encode_string(value: bytes) -> bytes:
    if not isinstance(value, bytes):
        raise TypeError("TupleHash tuple items and customization must be bytes")
    return left_encode(len(value) * 8) + value


def bytepad(value: bytes, width: int) -> bytes:
    if isinstance(width, bool) or not isinstance(width, int) or width <= 0:
        raise ValueError("width must be positive")
    result = left_encode(width) + value
    return result + (b"\x00" * ((-len(result)) % width))


def tuplehash256(items: Iterable[bytes], output_bits: int, customization: bytes = b"") -> bytes:
    """NIST SP 800-185 TupleHash256 with a fixed output length.

    This is a transparent research reference, not a production implementation.
    output_bits must be a non-negative multiple of 8.
    """
    if isinstance(output_bits, bool) or not isinstance(output_bits, int) or output_bits < 0 or output_bits >= (1 << 2040):
        raise ValueError("output_bits must satisfy 0 <= L < 2^2040")
    if output_bits % 8:
        raise ValueError("this byte-oriented reference accepts byte-aligned output only")
    if not isinstance(customization, bytes):
        raise TypeError("customization must be bytes")

    encoded_items = b"".join(encode_string(item) for item in items)
    new_x = encoded_items + right_encode(output_bits)
    function_name = b"TupleHash"
    prefix = bytepad(encode_string(function_name) + encode_string(customization), _RATE_SHAKE256)
    # cSHAKE256 domain separator (0x04); capacity = 512 bits; rate = 1088 bits.
    return _sponge(prefix + new_x, output_bits // 8, suffix=0x04)
