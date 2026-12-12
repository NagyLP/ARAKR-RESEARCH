"""CL-007 explicit elimination reconstruction and residual map.

ID: ARAKR-CL007-ELIMINATION-R1

Scope:
- Free-start SHA-256 compression.
- Fixed message schedule and SHA-256 round constants.
- Word arithmetic modulo 2**32.
- Explicit reconstruction for r = 1, 2, 3 only.
- No collision search, digest preimage claim, or security claim.

The elimination cascade reconstructs an eight-word candidate chaining state
from an eight-word target compression output and r free 32-bit words. It
automatically satisfies the last 8-r output equations. The remaining first
r discrepancies define G_r.

G_r(x) = 0 iff the reconstructed candidate is an exact preimage of C.

This does not mean that a collision has been found. A collision for one fixed
C requires two distinct free-word tuples x != y with G_r(x) = G_r(y) = 0.
For r=3, that collision question remains open.

Dependency: cl007_multirc_probe.py
"""
from __future__ import annotations

import argparse
import random

from cl007_multirc_probe import (
    MASK,
    abc_schedule,
    compress_r,
    elim1,
    elim2,
    elim3,
)


SUPPORTED_ROUNDS = (1, 2, 3)


def _normalize_words(words, expected_length: int, name: str) -> tuple[int, ...]:
    """Return canonical 32-bit words, rejecting the wrong vector length."""
    values = tuple(words)
    if len(values) != expected_length:
        raise ValueError(
            "%s must contain exactly %d words" % (name, expected_length)
        )
    return tuple(int(value) & MASK for value in values)


def _normalize_schedule(schedule, rounds: int) -> tuple[int, ...]:
    """Normalize a schedule and ensure all requested round words exist."""
    values = tuple(int(value) & MASK for value in schedule)
    if len(values) < rounds:
        raise ValueError("schedule must contain at least %d words" % rounds)
    return values


def reconstruct(C, free_words, rounds: int, schedule) -> tuple[int, ...]:
    """Reconstruct a candidate initial state H from C and r free words.

    Free words:
      rounds=1: (e,)
      rounds=2: (e, f)
      rounds=3: (e, f, g)

    For every target C and every free-word tuple, the reconstruction
    satisfies output coordinates rounds..7 (zero-based) by construction.
    The first 'rounds' output discrepancies are returned by residual().
    """
    if rounds not in SUPPORTED_ROUNDS:
        raise ValueError("Unit-coefficient elimination supports r=1,2,3 only")

    C32 = _normalize_words(C, 8, "C")
    free32 = _normalize_words(free_words, rounds, "free_words")
    W = _normalize_schedule(schedule, rounds)

    if rounds == 1:
        return elim1(C32, free32[0], W)
    if rounds == 2:
        return elim2(C32, free32[0], free32[1], W)
    return elim3(C32, free32[0], free32[1], free32[2], W)


def residual(C, free_words, rounds: int, schedule) -> tuple[int, ...]:
    """Evaluate the reduced residual map G_r in (Z/2**32 Z)^r.

    G_r(x) = (compress_r(reconstruct(C,x))[i] - C[i]) for i=0..r-1.

    The target C is normalized modulo 2**32 before both reconstruction and
    subtraction. The other 8-r output coordinates are eliminated exactly.
    Therefore G_r(x) == (0,...,0) iff the reconstructed H is a full
    eight-word preimage of C.
    """
    if rounds not in SUPPORTED_ROUNDS:
        raise ValueError("Unit-coefficient elimination supports r=1,2,3 only")

    C32 = _normalize_words(C, 8, "C")
    W = _normalize_schedule(schedule, rounds)
    H = reconstruct(C32, free_words, rounds, W)
    actual = compress_r(H, W, rounds)
    return tuple((actual[i] - C32[i]) & MASK for i in range(rounds))


def verify_candidate(C, free_words, rounds: int, schedule):
    """Check all eight output words; return (is_exact_preimage, H)."""
    if rounds not in SUPPORTED_ROUNDS:
        raise ValueError("Unit-coefficient elimination supports r=1,2,3 only")

    C32 = _normalize_words(C, 8, "C")
    W = _normalize_schedule(schedule, rounds)
    H = reconstruct(C32, free_words, rounds, W)
    return compress_r(H, W, rounds) == C32, H


def audit_reconstruction(samples: int = 200, seed: int = 20261210):
    """Run deterministic reconstruction and residual-map consistency checks.

    Part A: generate true preimages and reconstruct them with their original
    free words; verify all eight output words.

    Part B: generate arbitrary targets C and arbitrary free words; verify
    that the final 8-r output coordinates are satisfied automatically, and
    that G_r records exactly the first r output discrepancies.
    """
    if samples <= 0:
        raise ValueError("samples must be a positive integer")

    rng = random.Random(seed)
    W = abc_schedule()
    results = {}

    for rounds in SUPPORTED_ROUNDS:
        reconstructed = 0
        tail_constraints = 0
        residual_checks = 0

        for _ in range(samples):
            # Part A: reconstruct a known preimage from its original free words.
            H = tuple(rng.getrandbits(32) for _ in range(8))
            C = compress_r(H, W, rounds)
            free_words = H[4:4 + rounds]

            candidate = reconstruct(C, free_words, rounds, W)
            is_exact, checked_candidate = verify_candidate(
                C, free_words, rounds, W
            )
            if candidate == H and checked_candidate == H and is_exact:
                reconstructed += 1
            if residual(C, free_words, rounds, W) == (0,) * rounds and is_exact:
                residual_checks += 1

            # Part B: arbitrary target and arbitrary free coordinates.
            target = tuple(rng.getrandbits(32) for _ in range(8))
            arbitrary_free = tuple(
                rng.getrandbits(32) for _ in range(rounds)
            )
            candidate = reconstruct(target, arbitrary_free, rounds, W)
            actual = compress_r(candidate, W, rounds)

            if actual[rounds:] == target[rounds:]:
                tail_constraints += 1

            expected_residual = tuple(
                (actual[i] - target[i]) & MASK for i in range(rounds)
            )
            if residual(target, arbitrary_free, rounds, W) == expected_residual:
                residual_checks += 1

        # Each sample contributes two residual checks: one known preimage,
        # one arbitrary target/free-word combination.
        residual_total = 2 * samples
        status = (
            "PASS"
            if reconstructed == samples
            and tail_constraints == samples
            and residual_checks == residual_total
            else "FAIL"
        )
        results[rounds] = {
            "reconstructed": reconstructed,
            "reconstruction_total": samples,
            "tail_constraints": tail_constraints,
            "tail_total": samples,
            "residual_checks": residual_checks,
            "residual_total": residual_total,
            "status": status,
        }

    return results


def main() -> int:
    parser = argparse.ArgumentParser(
        description="CL-007 explicit elimination reconstruction audit"
    )
    parser.add_argument("--samples", type=int, default=200)
    parser.add_argument("--seed", type=int, default=20261210)
    args = parser.parse_args()

    try:
        results = audit_reconstruction(args.samples, args.seed)
    except ValueError as exc:
        parser.error(str(exc))

    print("CL-007 ELIMINATION RECONSTRUCTION AUDIT")
    print("scope: free-start, fixed abc schedule, modulo 2^32")
    for rounds, result in results.items():
        print(
            "r=%d: reconstruction=%d/%d | eliminated-tail=%d/%d "
            "| residual-check=%d/%d | residual=%d bits | %s"
            % (
                rounds,
                result["reconstructed"],
                result["reconstruction_total"],
                result["tail_constraints"],
                result["tail_total"],
                result["residual_checks"],
                result["residual_total"],
                32 * rounds,
                result["status"],
            )
        )

    success = all(item["status"] == "PASS" for item in results.values())
    print("AUDIT:", "PASS" if success else "FAIL")
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
