"""Exact exhaustive preimage-fiber analysis for explicitly finite domains.

ID: ARAKR-FINITE-FIBER-R1

This module is a small-domain reference backend. It enumerates every state in
an explicitly supplied finite sequence and groups states by their exact
forward output. It does not contain an SMT solver and does not scale to the
full 32-bit SHA-256 state space.

All state, output and property values must be hashable. The caller is
responsible for supplying the complete finite domain and a deterministic
forward map.
"""
from __future__ import annotations

from collections.abc import Sequence as SequenceABC
from dataclasses import dataclass
from types import MappingProxyType
from typing import Callable, Generic, Hashable, Mapping, Sequence, TypeVar


State = TypeVar("State", bound=Hashable)
Output = TypeVar("Output", bound=Hashable)
PropertyValue = TypeVar("PropertyValue", bound=Hashable)


@dataclass(frozen=True)
class PropertyAnalysis:
    """Exact property classification over one complete preimage fiber."""

    name: str
    status: str  # INCONSISTENT | UNIQUE | AMBIGUOUS
    values: tuple[Hashable, ...]
    witness_pair: tuple[Hashable, Hashable] | None = None


@dataclass(frozen=True)
class ObservationAnalysis:
    """Complete analysis for one requested output value."""

    observation: Hashable
    feasibility: str  # SAT | UNSAT; enumeration is complete by construction
    preimages: tuple[Hashable, ...]
    whole_state_status: str  # INCONSISTENT | UNIQUE | AMBIGUOUS
    properties: Mapping[str, PropertyAnalysis]


@dataclass(frozen=True)
class InjectivityAnalysis:
    """Global injectivity result over the explicitly enumerated domain."""

    is_injective: bool
    collision_output: Hashable | None = None
    collision_pair: tuple[Hashable, Hashable] | None = None


@dataclass(frozen=True)
class FiniteFiberIndex(Generic[State, Output]):
    """Immutable index of all preimages for every observed output."""

    domain: tuple[State, ...]
    fibers: Mapping[Output, tuple[State, ...]]

    def preimages(self, observation: Output) -> tuple[State, ...]:
        """Return every enumerated preimage; empty means no preimage exists."""
        return self.fibers.get(observation, ())

    def analyze(
        self,
        observation: Output,
        properties: Mapping[str, Callable[[State], PropertyValue]] | None = None,
    ) -> ObservationAnalysis:
        """Classify the full fiber and requested properties exactly."""
        fiber = self.preimages(observation)
        if not fiber:
            whole_state_status = "INCONSISTENT"
            feasibility = "UNSAT"
        elif len(fiber) == 1:
            whole_state_status = "UNIQUE"
            feasibility = "SAT"
        else:
            whole_state_status = "AMBIGUOUS"
            feasibility = "SAT"

        property_results: dict[str, PropertyAnalysis] = {}
        for name, projection in (properties or {}).items():
            if not isinstance(name, str) or not name:
                raise ValueError("property names must be non-empty strings")

            if not fiber:
                property_results[name] = PropertyAnalysis(
                    name=name,
                    status="INCONSISTENT",
                    values=(),
                )
                continue

            values: list[Hashable] = []
            seen: set[Hashable] = set()
            first_state_for_value: dict[Hashable, State] = {}
            for state in fiber:
                value = projection(state)
                try:
                    is_new = value not in seen
                    if is_new:
                        seen.add(value)
                        values.append(value)
                        first_state_for_value[value] = state
                except TypeError as exc:
                    raise TypeError(
                        "property %r returned an unhashable value" % name
                    ) from exc

            if len(values) == 1:
                result = PropertyAnalysis(
                    name=name,
                    status="UNIQUE",
                    values=tuple(values),
                )
            else:
                first_value, second_value = values[0], values[1]
                result = PropertyAnalysis(
                    name=name,
                    status="AMBIGUOUS",
                    values=tuple(values),
                    witness_pair=(
                        first_state_for_value[first_value],
                        first_state_for_value[second_value],
                    ),
                )
            property_results[name] = result

        return ObservationAnalysis(
            observation=observation,
            feasibility=feasibility,
            preimages=fiber,
            whole_state_status=whole_state_status,
            properties=MappingProxyType(property_results),
        )

    def injectivity(self) -> InjectivityAnalysis:
        """Return an exact global result, with a collision witness if present."""
        for output, fiber in self.fibers.items():
            if len(fiber) > 1:
                return InjectivityAnalysis(
                    is_injective=False,
                    collision_output=output,
                    collision_pair=(fiber[0], fiber[1]),
                )
        return InjectivityAnalysis(is_injective=True)


def enumerate_fibers(
    domain: Sequence[State],
    forward: Callable[[State], Output],
) -> FiniteFiberIndex[State, Output]:
    """Exhaustively index the complete finite domain by its forward output.

    A Sequence is required so its finite, explicit extent can be inspected.
    Duplicate states are rejected because silently deduplicating the domain
    could conceal a malformed model specification.
    """
    if not isinstance(domain, SequenceABC):
        raise TypeError("domain must be an explicit finite Sequence")
    states = tuple(domain)
    seen_states: set[State] = set()
    for state in states:
        try:
            if state in seen_states:
                raise ValueError("domain contains duplicate states: %r" % (state,))
            seen_states.add(state)
        except TypeError as exc:
            raise TypeError("domain states must be hashable") from exc

    mutable_fibers: dict[Output, list[State]] = {}
    for state in states:
        output = forward(state)
        try:
            mutable_fibers.setdefault(output, []).append(state)
        except TypeError as exc:
            raise TypeError("forward map returned an unhashable output") from exc

    frozen_fibers = {
        output: tuple(preimages) for output, preimages in mutable_fibers.items()
    }
    return FiniteFiberIndex(
        domain=states,
        fibers=MappingProxyType(frozen_fibers),
    )
