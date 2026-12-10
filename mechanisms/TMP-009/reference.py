"""Exact, standalone cyclic scheduling over rational coordinates.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved.
No open-source license has been granted.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction


def _rational(value: int | Fraction, name: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise ValueError(name + " must be an integer or Fraction")
    return Fraction(value)


@dataclass(frozen=True)
class Phase:
    name: str
    weight: Fraction

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("phase name must be nonempty")
        weight = _rational(self.weight, "weight")
        if weight <= 0:
            raise ValueError("phase weight must be positive")
        object.__setattr__(self, "weight", weight)


@dataclass(frozen=True)
class Segment:
    cycle_index: int
    phase_index: int
    phase_name: str
    start: Fraction
    end: Fraction


@dataclass(frozen=True)
class CyclicSchedule:
    epoch: Fraction
    period: Fraction
    phases: tuple[Phase, ...]

    def __post_init__(self) -> None:
        object.__setattr__(self, "epoch", _rational(self.epoch, "epoch"))
        period = _rational(self.period, "period")
        if period <= 0:
            raise ValueError("period must be positive")
        object.__setattr__(self, "period", period)
        if not isinstance(self.phases, tuple) or not self.phases or any(not isinstance(p, Phase) for p in self.phases):
            raise ValueError("phases must be a nonempty tuple of Phase")
        if len({p.name for p in self.phases}) != len(self.phases):
            raise ValueError("phase names must be unique")
        if sum((p.weight for p in self.phases), Fraction(0)) != 1:
            raise ValueError("phase weights must sum exactly to one")

    def phase_at(self, coordinate: int | Fraction) -> Segment:
        """Return the complete half-open phase containing the coordinate."""
        point = _rational(coordinate, "coordinate")
        cycle_index = (point - self.epoch) // self.period
        cycle_start = self.epoch + cycle_index * self.period
        phase_start = cycle_start
        for phase_index, phase in enumerate(self.phases):
            phase_end = phase_start + phase.weight * self.period
            if point < phase_end:
                return Segment(cycle_index, phase_index, phase.name, phase_start, phase_end)
            phase_start = phase_end
        raise AssertionError("phase partition failed")

    def segments(self, start: int | Fraction, end: int | Fraction) -> tuple[Segment, ...]:
        """Partition [start, end) into clipped, ordered phase segments."""
        cursor = _rational(start, "start")
        stop = _rational(end, "end")
        if stop < cursor:
            raise ValueError("end precedes start")
        result = []
        while cursor < stop:
            complete = self.phase_at(cursor)
            boundary = min(stop, complete.end)
            if boundary <= cursor:
                raise AssertionError("nonprogressing phase partition")
            result.append(Segment(complete.cycle_index, complete.phase_index,
                                  complete.phase_name, cursor, boundary))
            cursor = boundary
        return tuple(result)
