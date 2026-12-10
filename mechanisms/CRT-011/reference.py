"""Standalone two-pass ranked selection under per-label diversity caps.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved.
No open-source license has been granted.
"""

from __future__ import annotations

from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from math import isfinite
from types import MappingProxyType


def _require_nonempty_str(value: object, field_name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field_name} must be a nonempty string")
    return value


def _validate_score(value: object) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("score must be a finite number")
    try:
        numeric = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("score must be a finite number") from exc
    if not isfinite(numeric):
        raise ValueError("score must be a finite number")
    return 0.0 if numeric == 0.0 else numeric


def _normalize_labels(labels: object) -> Mapping[str, tuple[str, ...]]:
    if not isinstance(labels, Mapping):
        raise ValueError("labels must be a mapping")
    normalized: dict[str, tuple[str, ...]] = {}
    for dimension, raw_values in labels.items():
        dim = _require_nonempty_str(dimension, "dimension")
        if isinstance(raw_values, str):
            items = (_require_nonempty_str(raw_values, "label"),)
        elif isinstance(raw_values, (bytes, bytearray, Mapping)) or not isinstance(raw_values, Iterable):
            raise ValueError("dimension labels must be a string or iterable of strings")
        elif isinstance(raw_values, (set, frozenset)):
            validated = [_require_nonempty_str(item, "label") for item in raw_values]
            items = tuple(sorted(validated))
        else:
            validated = [_require_nonempty_str(item, "label") for item in raw_values]
            items = tuple(dict.fromkeys(validated))
        normalized[dim] = items
    return MappingProxyType(normalized)


@dataclass(frozen=True)
class Candidate:
    candidate_id: str
    score: float
    labels: Mapping[str, Sequence[str] | str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "candidate_id", _require_nonempty_str(self.candidate_id, "candidate_id"))
        object.__setattr__(self, "score", _validate_score(self.score))
        object.__setattr__(self, "labels", _normalize_labels(self.labels))


@dataclass(frozen=True)
class DiversityPolicy:
    limit: int
    caps: Mapping[str, Mapping[str, int]] = field(default_factory=dict)
    relaxed_dimensions: Iterable[str] = ()

    def __post_init__(self) -> None:
        if isinstance(self.limit, bool) or not isinstance(self.limit, int) or self.limit < 1:
            raise ValueError("limit must be a positive integer")
        if not isinstance(self.caps, Mapping):
            raise ValueError("caps must be a mapping")
        frozen_caps: dict[str, Mapping[str, int]] = {}
        for dimension, label_caps in self.caps.items():
            dim = _require_nonempty_str(dimension, "cap dimension")
            if not isinstance(label_caps, Mapping):
                raise ValueError("per-label caps must be a mapping")
            inner: dict[str, int] = {}
            for label, cap in label_caps.items():
                lbl = _require_nonempty_str(label, "cap label")
                if isinstance(cap, bool) or not isinstance(cap, int) or cap < 0:
                    raise ValueError("cap must be a nonnegative integer")
                inner[lbl] = cap
            frozen_caps[dim] = MappingProxyType(inner)
        object.__setattr__(self, "caps", MappingProxyType(frozen_caps))

        if isinstance(self.relaxed_dimensions, (str, bytes, bytearray, Mapping)) or not isinstance(
            self.relaxed_dimensions, Iterable
        ):
            raise ValueError("relaxed_dimensions must be an iterable of dimension names")
        relaxed = frozenset(_require_nonempty_str(dim, "relaxed dimension") for dim in self.relaxed_dimensions)
        object.__setattr__(self, "relaxed_dimensions", relaxed)


@dataclass(frozen=True)
class CapConstraint:
    dimension: str
    label: str
    current_count: int
    cap: int


@dataclass(frozen=True)
class SelectionDecision:
    candidate_id: str
    score: float
    rank: int
    pass_number: int
    selected: bool
    reason: str
    blocking_caps: tuple[CapConstraint, ...] = ()
    waived_caps: tuple[CapConstraint, ...] = ()


@dataclass(frozen=True)
class SelectionResult:
    selected: tuple[Candidate, ...]
    trace: tuple[SelectionDecision, ...]
    pass1_trace: tuple[SelectionDecision, ...]
    pass2_trace: tuple[SelectionDecision, ...]
    counts: Mapping[str, Mapping[str, int]]
    limit: int
    exhausted: bool


def select_diverse(candidates: Iterable[Candidate], policy: DiversityPolicy) -> SelectionResult:
    """Select up to policy.limit candidates across two ranked passes.

    Candidates are ranked by descending finite score, then ascending
    candidate_id. Pass 1 enforces all explicit per-label caps. If slots
    remain, Pass 2 reconsiders unselected candidates in rank order while
    waiving caps in policy.relaxed_dimensions and keeping all other caps
    enforced against cumulative counts.
    """
    if not isinstance(policy, DiversityPolicy):
        raise ValueError("policy must be a DiversityPolicy")
    if isinstance(candidates, (str, bytes, bytearray, Mapping)) or not isinstance(candidates, Iterable):
        raise ValueError("candidates must be an iterable of Candidate")

    pool = tuple(candidates)
    seen_ids: set[str] = set()
    for candidate in pool:
        if not isinstance(candidate, Candidate):
            raise ValueError("all items in candidates must be Candidate instances")
        if candidate.candidate_id in seen_ids:
            raise ValueError(f"duplicate candidate_id: {candidate.candidate_id!r}")
        seen_ids.add(candidate.candidate_id)

    ranked = tuple(
        enumerate(sorted(pool, key=lambda item: (-item.score, item.candidate_id)), start=1)
    )

    counts: dict[str, dict[str, int]] = {}
    selected: list[Candidate] = []
    selected_ids: set[str] = set()

    def evaluate_caps(
        candidate: Candidate, *, relaxed: frozenset[str]
    ) -> tuple[tuple[CapConstraint, ...], tuple[CapConstraint, ...]]:
        blocking: list[CapConstraint] = []
        waived: list[CapConstraint] = []
        for dimension, label_tuple in sorted(candidate.labels.items()):
            dim_caps = policy.caps.get(dimension)
            if dim_caps is None:
                continue
            dim_counts = counts.get(dimension, {})
            for label in sorted(label_tuple):
                cap = dim_caps.get(label)
                if cap is None:
                    continue
                current = dim_counts.get(label, 0)
                if current >= cap:
                    constraint = CapConstraint(dimension, label, current, cap)
                    if dimension in relaxed:
                        waived.append(constraint)
                    else:
                        blocking.append(constraint)
        return tuple(blocking), tuple(waived)

    def record_selection(candidate: Candidate) -> None:
        selected.append(candidate)
        selected_ids.add(candidate.candidate_id)
        for dimension, label_tuple in candidate.labels.items():
            dim_counts = counts.setdefault(dimension, {})
            for label in label_tuple:
                dim_counts[label] = dim_counts.get(label, 0) + 1

    pass1_trace: list[SelectionDecision] = []
    for rank, candidate in ranked:
        if len(selected) >= policy.limit:
            break
        blocking, _ = evaluate_caps(candidate, relaxed=frozenset())
        if not blocking:
            record_selection(candidate)
            pass1_trace.append(
                SelectionDecision(
                    candidate_id=candidate.candidate_id,
                    score=candidate.score,
                    rank=rank,
                    pass_number=1,
                    selected=True,
                    reason="selected",
                )
            )
        else:
            pass1_trace.append(
                SelectionDecision(
                    candidate_id=candidate.candidate_id,
                    score=candidate.score,
                    rank=rank,
                    pass_number=1,
                    selected=False,
                    reason="cap_exceeded",
                    blocking_caps=blocking,
                )
            )

    pass2_trace: list[SelectionDecision] = []
    if len(selected) < policy.limit:
        for rank, candidate in ranked:
            if len(selected) >= policy.limit:
                break
            if candidate.candidate_id in selected_ids:
                continue
            blocking, waived = evaluate_caps(candidate, relaxed=policy.relaxed_dimensions)
            if not blocking:
                record_selection(candidate)
                pass2_trace.append(
                    SelectionDecision(
                        candidate_id=candidate.candidate_id,
                        score=candidate.score,
                        rank=rank,
                        pass_number=2,
                        selected=True,
                        reason="selected_relaxed" if waived else "selected",
                        waived_caps=waived,
                    )
                )
            else:
                pass2_trace.append(
                    SelectionDecision(
                        candidate_id=candidate.candidate_id,
                        score=candidate.score,
                        rank=rank,
                        pass_number=2,
                        selected=False,
                        reason="cap_exceeded",
                        blocking_caps=blocking,
                        waived_caps=waived,
                    )
                )

    frozen_counts = MappingProxyType(
        {
            dim: MappingProxyType(dict(sorted(label_counts.items())))
            for dim, label_counts in sorted(counts.items())
        }
    )
    return SelectionResult(
        selected=tuple(selected),
        trace=tuple(pass1_trace + pass2_trace),
        pass1_trace=tuple(pass1_trace),
        pass2_trace=tuple(pass2_trace),
        counts=frozen_counts,
        limit=policy.limit,
        exhausted=len(selected) < policy.limit,
    )
