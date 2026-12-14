"""Fixed-target r=3 solver over the exact 96-bit reduced residual map.

The target is fixed from a preregistered known state. The solver variables are
only the three free words (e,f,g); the other five output equations are
satisfied identically by the validated elimination reconstruction.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from typing import Sequence

import z3

from cl007_bitvector import (
    big_sigma1_bv,
    choose_bv,
    compress_bv,
    evaluate_compress_bv,
)
from cl007_elimination import reconstruct
from cl007_multirc_probe import K, MASK, abc_schedule, compress_r
from sha02_genesis_reference import SHA256_K
from sha256_round_inverse import forward_round

WORD_BITS = 32
ROUNDS = 3
DEFAULT_KNOWN_STATE = (
    0x243F6A88, 0x85A308D3, 0x13198A2E, 0x03707344,
    0xA4093822, 0x299F31D0, 0x082EFA98, 0xEC4E6C89,
)

class ReducedResidualModelError(RuntimeError):
    """Raised when a reduced-residual expression violates its reference."""

@dataclass(frozen=True)
class FixedTargetR3ResidualQuery:
    schedule: tuple[int, ...]
    known_preimage: tuple[int, ...]
    target: tuple[int, ...]
    known_free_words: tuple[int, int, int]
    free_words: tuple[z3.BitVecRef, z3.BitVecRef, z3.BitVecRef]
    solver: z3.Solver
    formula_smt2: str
    formula_sha256: str
    solver_version: str
    symbolic_bits: int = 96

@dataclass(frozen=True)
class FixedTargetR3ResidualResult:
    status: str
    rounds: int
    schedule_prefix: tuple[int, int, int]
    known_preimage: tuple[int, ...]
    target: tuple[int, ...]
    known_free_words: tuple[int, int, int]
    alternate_free_words: tuple[int, int, int] | None
    alternate_preimage: tuple[int, ...] | None
    reason_unknown: str | None
    formula_smt2: str
    formula_sha256: str
    solver_version: str
    symbolic_bits: int = 96
    constrained_residual_words: int = 3
    eliminated_output_words: int = 5

def _normalize_state(state: Sequence[int], name: str) -> tuple[int, ...]:
    values = tuple(state)
    if len(values) != 8:
        raise ValueError(f"{name} must contain exactly eight words")
    return tuple(int(value) & MASK for value in values)

def _normalize_schedule(schedule: Sequence[int]) -> tuple[int, ...]:
    values = tuple(int(value) & MASK for value in schedule)
    if len(values) < ROUNDS:
        raise ValueError("schedule must contain at least three words")
    return values

def _bv(value: int) -> z3.BitVecNumRef:
    return z3.BitVecVal(int(value) & MASK, WORD_BITS)

def symbolic_reconstruct_r3(
    target: Sequence[int],
    free_words: Sequence[z3.BitVecRef],
    schedule: Sequence[int],
) -> tuple[z3.BitVecRef, ...]:
    """Symbolically reproduce elim3() over exact 32-bit bit-vectors."""
    C = _normalize_state(target, "target")
    W = _normalize_schedule(schedule)
    if len(free_words) != 3:
        raise ValueError("free_words must contain exactly e, f, g")
    e, f, g = tuple(free_words)
    for name, value in zip(("e", "f", "g"), (e, f, g)):
        if not z3.is_bv(value) or value.size() != WORD_BITS:
            raise TypeError(f"{name} must be a 32-bit bit-vector")
    h = _bv(C[7]) - e
    T1 = h + big_sigma1_bv(e) + choose_bv(e, f, g) + _bv(K[0]) + _bv(W[0])
    a = g + _bv(C[3]) + T1 - _bv(C[6])
    d = _bv(C[3]) - a
    u = d + T1
    T1p = g + big_sigma1_bv(u) + choose_bv(u, e, f) + _bv(K[1]) + _bv(W[1])
    c = _bv(C[5]) - f - T1p
    v = c + T1p
    T1pp = f + big_sigma1_bv(v) + choose_bv(v, u, e) + _bv(K[2]) + _bv(W[2])
    b = _bv(C[4]) - e - T1pp
    return (a, b, c, d, e, f, g, h)

def _independent_compress_r(
    state: Sequence[int], schedule: Sequence[int]
) -> tuple[int, ...]:
    """Separate Python round implementation with the independent K table."""
    initial = _normalize_state(state, "state")
    W = _normalize_schedule(schedule)
    working = initial
    for t in range(ROUNDS):
        working = forward_round(working, W[t], SHA256_K[t])
    return tuple((initial[i] + working[i]) & MASK for i in range(8))

def _formula_digest(formula: str) -> str:
    return hashlib.sha256(formula.encode("utf-8")).hexdigest()

def build_fixed_target_r3_residual_query(
    known_preimage: Sequence[int] = DEFAULT_KNOWN_STATE,
    schedule: Sequence[int] | None = None,
    timeout_ms: int = 60000,
) -> FixedTargetR3ResidualQuery:
    """Build the complete 96-bit free-tuple query for one exact target."""
    if type(timeout_ms) is not int or timeout_ms <= 0:
        raise ValueError("timeout_ms must be a positive integer")
    known = _normalize_state(known_preimage, "known_preimage")
    W = _normalize_schedule(abc_schedule() if schedule is None else schedule)
    target = compress_r(known, W, ROUNDS)
    known_free = (known[4], known[5], known[6])

    # Pre-flight: the published Python elimination must reconstruct H0.
    if reconstruct(target, known_free, ROUNDS, W) != known:
        raise ReducedResidualModelError("known state does not reconstruct from its free tuple")

    solver = z3.Solver()
    solver.set(timeout=timeout_ms)
    e = z3.BitVec("cl007_r3_residual_e", WORD_BITS)
    f = z3.BitVec("cl007_r3_residual_f", WORD_BITS)
    g = z3.BitVec("cl007_r3_residual_g", WORD_BITS)
    free = (e, f, g)
    symbolic_state = symbolic_reconstruct_r3(target, free, W)
    symbolic_output = compress_bv(symbolic_state, W, ROUNDS)

    # The r=3 elimination theorem makes output coordinates 3..7 exact by
    # construction. The solver therefore constrains only G_(3,C)(e,f,g).
    solver.add(*[
        symbolic_output[i] == _bv(target[i])
        for i in range(ROUNDS)
    ])
    solver.add(z3.Or(
        e != _bv(known_free[0]),
        f != _bv(known_free[1]),
        g != _bv(known_free[2]),
    ))
    formula = solver.to_smt2()
    return FixedTargetR3ResidualQuery(
        schedule=W,
        known_preimage=known,
        target=target,
        known_free_words=known_free,
        free_words=free,
        solver=solver,
        formula_smt2=formula,
        formula_sha256=_formula_digest(formula),
        solver_version=z3.get_version_string(),
    )

def solve_fixed_target_r3_residual_query(
    query: FixedTargetR3ResidualQuery,
) -> FixedTargetR3ResidualResult:
    """Run the preregistered query and retain SAT/UNSAT/UNKNOWN exactly."""
    executed_formula = query.solver.to_smt2()
    executed_digest = _formula_digest(executed_formula)
    status = query.solver.check()

    if status == z3.unknown:
        return FixedTargetR3ResidualResult(
            status="UNKNOWN",
            rounds=ROUNDS,
            schedule_prefix=query.schedule[:3],
            known_preimage=query.known_preimage,
            target=query.target,
            known_free_words=query.known_free_words,
            alternate_free_words=None,
            alternate_preimage=None,
            reason_unknown=query.solver.reason_unknown(),
            formula_smt2=executed_formula,
            formula_sha256=executed_digest,
            solver_version=query.solver_version,
        )
    if status == z3.unsat:
        return FixedTargetR3ResidualResult(
            status="NO_ALTERNATE_PREIMAGE_FOR_THIS_TARGET",
            rounds=ROUNDS,
            schedule_prefix=query.schedule[:3],
            known_preimage=query.known_preimage,
            target=query.target,
            known_free_words=query.known_free_words,
            alternate_free_words=None,
            alternate_preimage=None,
            reason_unknown=None,
            formula_smt2=executed_formula,
            formula_sha256=executed_digest,
            solver_version=query.solver_version,
        )

    model = query.solver.model()
    alternate_free = tuple(
        model.eval(word, model_completion=True).as_long()
        for word in query.free_words
    )
    if alternate_free == query.known_free_words:
        raise ReducedResidualModelError("solver returned the excluded known free tuple")

    alternate = reconstruct(query.target, alternate_free, ROUNDS, query.schedule)
    if alternate == query.known_preimage:
        raise ReducedResidualModelError("alternate free tuple reconstructed the known state")

    # Three exact forward paths: the existing Python reference, the separately
    # implemented round path, and the repository's Z3 BitVec forward model.
    python_output = compress_r(alternate, query.schedule, ROUNDS)
    independent_output = _independent_compress_r(alternate, query.schedule)
    bitvector_output = evaluate_compress_bv(alternate, query.schedule, ROUNDS)
    if not (
        python_output == query.target
        and independent_output == query.target
        and bitvector_output == query.target
    ):
        raise ReducedResidualModelError("SAT witness failed an independent forward check")

    return FixedTargetR3ResidualResult(
        status="ALTERNATE_PREIMAGE_FOUND",
        rounds=ROUNDS,
        schedule_prefix=query.schedule[:3],
        known_preimage=query.known_preimage,
        target=query.target,
        known_free_words=query.known_free_words,
        alternate_free_words=alternate_free,
        alternate_preimage=alternate,
        reason_unknown=None,
        formula_smt2=executed_formula,
        formula_sha256=executed_digest,
        solver_version=query.solver_version,
    )
