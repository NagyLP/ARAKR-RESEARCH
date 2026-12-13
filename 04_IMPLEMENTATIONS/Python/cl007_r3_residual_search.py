"""Exact 96-bit reduced-fiber query for the three-round CL-007 map.

For a fixed target C, the r=3 elimination parametrization expresses every
candidate preimage by x=(e,f,g) in (Z/2^32Z)^3. This searches for a second
root after excluding the known root. UNSAT is target-specific, not global.
"""
from __future__ import annotations
from dataclasses import dataclass
import hashlib
from typing import Sequence
import z3
from cl007_bitvector import compress_bv
from cl007_elimination import reconstruct, residual
from cl007_multirc_probe import K, MASK, abc_schedule, compress_r
from sha256_round_inverse import SHA256_K, forward_round

class R3ResidualContractError(RuntimeError):
    """Raised when a symbolic result fails exact full-output verification."""

def _word(value: int) -> int:
    if type(value) is not int:
        raise TypeError("word values must be integers")
    return value & MASK

def _bv(value: int) -> z3.BitVecNumRef:
    return z3.BitVecVal(value & MASK, 32)

def _sigma1(value: z3.BitVecRef) -> z3.BitVecRef:
    return z3.RotateRight(value, 6) ^ z3.RotateRight(value, 11) ^ z3.RotateRight(value, 25)

def _choose(x: z3.BitVecRef, y: z3.BitVecRef, z: z3.BitVecRef) -> z3.BitVecRef:
    return (x & y) ^ ((~x) & z)

def reconstruct_r3_state_bv(target: Sequence[int], free_words: Sequence[z3.BitVecRef],
                            schedule: Sequence[int]) -> tuple[z3.BitVecRef, ...]:
    """Symbolic equivalent of the exact r=3 elimination reconstruction."""
    c = tuple(_word(value) for value in target)
    w = tuple(_word(value) for value in schedule)
    if len(c) != 8:
        raise ValueError("target must contain eight words")
    if len(free_words) != 3:
        raise ValueError("r=3 requires exactly three free words e,f,g")
    if len(w) < 3:
        raise ValueError("schedule must contain at least three words")
    e, f, g = free_words
    for index, value in enumerate(free_words):
        if not z3.is_bv(value) or value.size() != 32:
            raise TypeError(f"free_words[{index}] must be BitVec(32)")
    h = _bv(c[7]) - e
    t1_0 = h + _sigma1(e) + _choose(e, f, g) + _bv(K[0]) + _bv(w[0])
    d = _bv(c[6]) - g - t1_0
    a = _bv(c[3]) - d
    u = d + t1_0
    t1_1 = g + _sigma1(u) + _choose(u, e, f) + _bv(K[1]) + _bv(w[1])
    c_word = _bv(c[5]) - f - t1_1
    v = c_word + t1_1
    t1_2 = f + _sigma1(v) + _choose(v, u, e) + _bv(K[2]) + _bv(w[2])
    b = _bv(c[4]) - e - t1_2
    return (a, b, c_word, d, e, f, g, h)

def reduced_residual_bv(target: Sequence[int], free_words: Sequence[z3.BitVecRef],
                        schedule: Sequence[int]) -> tuple[z3.BitVecRef, ...]:
    """Return the three exact residual coordinates G_3(x)."""
    state = reconstruct_r3_state_bv(target, free_words, schedule)
    output = compress_bv(state, schedule, 3)
    return tuple(output[index] - _bv(target[index]) for index in range(3))

@dataclass(frozen=True)
class R3AlternatePreimageQuery:
    schedule: tuple[int, ...]
    known_preimage: tuple[int, ...]
    target: tuple[int, ...]
    known_free_words: tuple[int, int, int]
    candidate_free_words: tuple[z3.BitVecRef, ...]
    solver: z3.Solver
    formula_smt2: str
    formula_sha256: str
    solver_version: str
    timeout_ms: int

@dataclass(frozen=True)
class R3AlternatePreimageResult:
    status: str
    known_preimage: tuple[int, ...]
    target: tuple[int, ...]
    alternate_preimage: tuple[int, ...] | None
    alternate_free_words: tuple[int, int, int] | None
    common_output: tuple[int, ...] | None
    reason_unknown: str | None
    formula_smt2: str
    formula_sha256: str
    solver_version: str
    timeout_ms: int

def build_r3_alternate_preimage_query(known_preimage: Sequence[int],
                                      schedule: Sequence[int] | None = None,
                                      timeout_ms: int = 60000) -> R3AlternatePreimageQuery:
    """Build a 96-symbolic-bit query for a second root of one fixed target."""
    if type(timeout_ms) is not int or timeout_ms <= 0:
        raise ValueError("timeout_ms must be a positive integer")
    known = tuple(_word(value) for value in known_preimage)
    if len(known) != 8:
        raise ValueError("known_preimage must contain eight words")
    words = tuple(_word(value) for value in (schedule if schedule is not None else abc_schedule()))
    if len(words) < 3:
        raise ValueError("schedule must contain at least three words")
    target = compress_r(known, words, 3)
    known_free = (known[4], known[5], known[6])
    solver = z3.Solver()
    solver.set(timeout=timeout_ms)
    free = tuple(z3.BitVec(f"cl007_r3_fiber_{i}", 32) for i in range(3))
    residual_words = reduced_residual_bv(target, free, words)
    solver.add(*(item == _bv(0) for item in residual_words))
    solver.add(z3.Or(*(free[i] != _bv(known_free[i]) for i in range(3))))
    formula = solver.to_smt2()
    return R3AlternatePreimageQuery(words, known, target, known_free, free, solver,
                                    formula, hashlib.sha256(formula.encode("utf-8")).hexdigest(),
                                    z3.get_version_string(), timeout_ms)

def _independent_compress_r3(state: Sequence[int], schedule: Sequence[int]) -> tuple[int, ...]:
    initial = tuple(value & MASK for value in state)
    working = initial
    for index in range(3):
        working = forward_round(working, schedule[index], SHA256_K[index])
    return tuple((initial[i] + working[i]) & MASK for i in range(8))

def solve_r3_alternate_preimage_query(query: R3AlternatePreimageQuery) -> R3AlternatePreimageResult:
    """Execute the query and verify SAT witnesses through two Python round paths."""
    formula = query.solver.to_smt2()
    digest = hashlib.sha256(formula.encode("utf-8")).hexdigest()
    status = query.solver.check()
    if status == z3.unknown:
        return R3AlternatePreimageResult(
            "UNKNOWN", query.known_preimage, query.target, None, None, None,
            query.solver.reason_unknown(), formula, digest, query.solver_version, query.timeout_ms)
    if status == z3.unsat:
        return R3AlternatePreimageResult(
            "NO_ALTERNATE_PREIMAGE_FOR_TARGET", query.known_preimage, query.target,
            None, None, None, None, formula, digest, query.solver_version, query.timeout_ms)
    model = query.solver.model()
    free = tuple(model.eval(word, model_completion=True).as_long()
                 for word in query.candidate_free_words)
    if free == query.known_free_words:
        raise R3ResidualContractError("solver returned the excluded known free-word tuple")
    candidate = reconstruct(query.target, free, 3, query.schedule)
    reference = compress_r(candidate, query.schedule, 3)
    independent = _independent_compress_r3(candidate, query.schedule)
    if candidate == query.known_preimage or reference != query.target or independent != query.target:
        raise R3ResidualContractError("SAT candidate failed distinctness or full-output recompression")
    if residual(query.target, free, 3, query.schedule) != (0, 0, 0):
        raise R3ResidualContractError("SAT candidate does not have zero reduced residual")
    return R3AlternatePreimageResult(
        "ALTERNATE_PREIMAGE_FOUND", query.known_preimage, query.target,
        candidate, free, reference, None, formula, digest, query.solver_version, query.timeout_ms)
