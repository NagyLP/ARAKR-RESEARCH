"""Shared, conservative result contract for finite preimage and bijectivity searches."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Hashable, Sequence

FIBER_CLASSIFICATIONS = {"ZERO", "UNIQUE", "MULTIPLE", "UNKNOWN"}
BIJECTIVITY_CLASSIFICATIONS = {"BIJECTIVE", "NON_BIJECTIVE", "UNKNOWN"}

@dataclass(frozen=True)
class PreimageFiberSummary:
    target: Hashable
    classification: str
    solver_status: str
    complete: bool
    preimages: tuple[Hashable, ...]
    count_lower_bound: int
    reason_unknown: str | None = None
    formula_sha256: str | None = None
    scope: str = "NOT_RECORDED"

    def __post_init__(self) -> None:
        if self.classification not in FIBER_CLASSIFICATIONS:
            raise ValueError("invalid fiber classification")
        if type(self.complete) is not bool:
            raise TypeError("complete must be bool")
        if self.count_lower_bound != len(self.preimages):
            raise ValueError("count_lower_bound must equal retained distinct witnesses")
        if self.classification == "ZERO" and (not self.complete or self.preimages):
            raise ValueError("ZERO requires a complete search and no preimages")
        if self.classification == "UNIQUE" and (not self.complete or len(self.preimages) != 1):
            raise ValueError("UNIQUE requires a complete search and one preimage")
        if self.classification == "MULTIPLE" and len(self.preimages) < 2:
            raise ValueError("MULTIPLE requires two distinct witnesses")
        if self.classification == "UNKNOWN" and self.complete:
            raise ValueError("UNKNOWN must represent an incomplete search")

@dataclass(frozen=True)
class BijectivitySummary:
    classification: str
    solver_status: str
    complete_domain_query: bool
    equal_finite_cardinality_assumed: bool
    witness_pair: tuple[Hashable, Hashable] | None = None
    common_output: Hashable | None = None
    reason_unknown: str | None = None
    formula_sha256: str | None = None
    scope: str = "NOT_RECORDED"

    def __post_init__(self) -> None:
        if self.classification not in BIJECTIVITY_CLASSIFICATIONS:
            raise ValueError("invalid bijectivity classification")
        if self.classification == "NON_BIJECTIVE":
            if self.witness_pair is None or self.witness_pair[0] == self.witness_pair[1]:
                raise ValueError("NON_BIJECTIVE requires distinct input witnesses")
        if self.classification == "BIJECTIVE":
            if not self.complete_domain_query or not self.equal_finite_cardinality_assumed:
                raise ValueError("BIJECTIVE requires a complete query and equal finite cardinalities")

def _distinct(values: Sequence[Hashable]) -> tuple[Hashable, ...]:
    retained: list[Hashable] = []
    seen: set[Hashable] = set()
    for value in values:
        try:
            if value not in seen:
                seen.add(value)
                retained.append(value)
        except TypeError as exc:
            raise TypeError("preimage witnesses must be hashable") from exc
    return tuple(retained)

def classify_fiber(target: Hashable, preimages: Sequence[Hashable], *,
                   solver_status: str, complete: bool,
                   reason_unknown: str | None = None,
                   formula_sha256: str | None = None,
                   scope: str = "NOT_RECORDED") -> PreimageFiberSummary:
    """Two witnesses prove MULTIPLE; ZERO/UNIQUE require complete search."""
    if solver_status not in {"SAT", "UNSAT", "UNKNOWN", "EXHAUSTIVE", "NOT_RUN"}:
        raise ValueError("unsupported solver_status")
    if type(complete) is not bool:
        raise TypeError("complete must be bool")
    witnesses = _distinct(preimages)
    if len(witnesses) >= 2:
        classification = "MULTIPLE"
    elif complete:
        if solver_status == "UNKNOWN":
            raise ValueError("complete result cannot have UNKNOWN solver status")
        classification = "UNIQUE" if len(witnesses) == 1 else "ZERO"
    else:
        classification = "UNKNOWN"
    return PreimageFiberSummary(target, classification, solver_status, complete,
                                witnesses, len(witnesses), reason_unknown,
                                formula_sha256, scope)

def summarize_z3_fiber(result: Any, *, scope: str = "finite Z3 model") -> PreimageFiberSummary:
    return classify_fiber(result.observation, result.preimages,
                           solver_status=result.status, complete=result.complete,
                           reason_unknown=result.reason_unknown,
                           formula_sha256=result.formula_sha256, scope=scope)

def summarize_fixed_target_result(result: Any) -> PreimageFiberSummary:
    status = result.status
    known = result.known_preimage
    alternate = result.alternate_preimage
    scope = f"r={result.rounds}; fixed target; fixed schedule"
    if status == "ALTERNATE_PREIMAGE_FOUND":
        return classify_fiber(result.target, (known, alternate), solver_status="SAT",
                              complete=False, formula_sha256=result.formula_sha256, scope=scope)
    if status == "NO_ALTERNATE_PREIMAGE_FOR_TARGET":
        return classify_fiber(result.target, (known,), solver_status="UNSAT",
                              complete=True, formula_sha256=result.formula_sha256, scope=scope)
    return classify_fiber(result.target, (known,), solver_status="UNKNOWN",
                           complete=False, reason_unknown=result.reason_unknown,
                           formula_sha256=result.formula_sha256, scope=scope)

def summarize_global_pair_query(result: Any, *, equal_finite_cardinality: bool = True,
                                scope: str | None = None) -> BijectivitySummary:
    status = result.status
    formula_hash = getattr(result, "formula_sha256", None)
    if status == "COLLISION_FOUND":
        pair = (result.left_state, result.right_state)
        if pair[0] is None or pair[1] is None or pair[0] == pair[1]:
            raise ValueError("collision result lacks a distinct-state witness")
        return BijectivitySummary("NON_BIJECTIVE", "SAT",
                                  bool(result.complete_domain_query),
                                  equal_finite_cardinality, pair,
                                  result.common_output, None, formula_hash,
                                  scope or f"r={result.rounds}; fixed schedule; free-start compression")
    if status == "INJECTIVE_FOR_FIXED_SCHEDULE" and result.complete_domain_query:
        classification = "BIJECTIVE" if equal_finite_cardinality else "UNKNOWN"
        return BijectivitySummary(classification, "UNSAT", True,
                                  equal_finite_cardinality, formula_sha256=formula_hash,
                                  scope=scope or f"r={result.rounds}; complete fixed-schedule pair domain")
    return BijectivitySummary("UNKNOWN",
                              "UNKNOWN" if status == "UNKNOWN" else status,
                              bool(getattr(result, "complete_domain_query", False)),
                              equal_finite_cardinality,
                              reason_unknown=getattr(result, "reason_unknown", None),
                              formula_sha256=formula_hash,
                              scope=scope or f"r={getattr(result, 'rounds', 'NOT_RECORDED')}; bounded or modified query")
