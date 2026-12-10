"""Canonical, local event records with explicit value and time semantics."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from enum import Enum
from typing import Any, Mapping

from .codec import content_fingerprint, freeze_json, json_value, canonical_json
from .contracts import Provenance, ValidationError, nonempty


class ValueState(str, Enum):
    PRESENT = "present"
    NEUTRAL = "neutral"
    MISSING = "missing"
    UNAVAILABLE = "unavailable"


@dataclass(frozen=True)
class RecordValue:
    state: ValueState
    value: Any = None

    def __post_init__(self):
        if not isinstance(self.state, ValueState):
            raise ValidationError("invalid value state")
        if self.state in (ValueState.MISSING, ValueState.UNAVAILABLE, ValueState.NEUTRAL):
            if self.value is not None:
                raise ValidationError("non-present state cannot carry a value")
        elif self.value is None:
            raise ValidationError("present state requires a value")
        else:
            object.__setattr__(self, "value", freeze_json(self.value))

    def to_dict(self) -> dict[str, Any]:
        return {"state": self.state.value, "value": json_value(self.value)}

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "RecordValue":
        try:
            if not isinstance(data, Mapping) or set(data) != {"state", "value"}:
                raise ValidationError("invalid value schema")
            return cls(ValueState(data["state"]), data["value"])
        except ValueError as error:
            raise ValidationError("invalid value state") from error


def _utc(value: datetime, name: str) -> datetime:
    if not isinstance(value, datetime) or value.tzinfo is None or value.utcoffset() is None:
        raise ValidationError(name + " requires an aware datetime")
    return value.astimezone(timezone.utc)


@dataclass(frozen=True)
class TimeInterval:
    """Closed UTC interval [start, end]; zero length denotes one instant."""
    start: datetime
    end: datetime

    def __post_init__(self):
        start = _utc(self.start, "start")
        end = _utc(self.end, "end")
        if end < start:
            raise ValidationError("interval end precedes start")
        object.__setattr__(self, "start", start)
        object.__setattr__(self, "end", end)

    def to_dict(self) -> dict[str, str]:
        return {"start": self.start.isoformat(), "end": self.end.isoformat()}

    def contains(self, timestamp: datetime) -> bool:
        instant = _utc(timestamp, "timestamp")
        return self.start <= instant <= self.end

    def overlaps(self, other: "TimeInterval") -> bool:
        if not isinstance(other, TimeInterval):
            raise ValidationError("TimeInterval required")
        return self.start <= other.end and other.start <= self.end

    @classmethod
    def from_dict(cls, data: Mapping[str, str]) -> "TimeInterval":
        try:
            if not isinstance(data, Mapping) or set(data) != {"start", "end"}:
                raise ValidationError("invalid interval schema")
            return cls(datetime.fromisoformat(data["start"]), datetime.fromisoformat(data["end"]))
        except (TypeError, ValueError) as error:
            raise ValidationError("invalid interval timestamp") from error


class RecordConflictError(ValidationError):
    """One stable record ID names differing content."""


@dataclass(frozen=True)
class CanonicalEvent:
    record_id: str
    interval: TimeInterval
    provenance: Provenance
    payload: RecordValue
    parent_ids: tuple[str, ...] = ()
    upstream_source_ids: tuple[str, ...] = ()
    supersedes_id: str | None = None

    def __post_init__(self):
        nonempty(self.record_id, "record_id")
        if not isinstance(self.interval, TimeInterval) or not isinstance(self.provenance, Provenance) or not isinstance(self.payload, RecordValue):
            raise ValidationError("interval, provenance and payload required")
        if self.provenance.record_id != self.record_id:
            raise ValidationError("provenance record ID mismatch")
        for name in ("parent_ids", "upstream_source_ids"):
            values = getattr(self, name)
            if not isinstance(values, tuple) or any(not isinstance(v, str) or not v.strip() for v in values) or len(values) != len(set(values)):
                raise ValidationError("invalid " + name)
            object.__setattr__(self, name, tuple(sorted(values)))
        if self.record_id in self.parent_ids or self.supersedes_id == self.record_id:
            raise ValidationError("self-reference")
        if self.supersedes_id is not None:
            nonempty(self.supersedes_id, "supersedes_id")

    def to_dict(self) -> dict[str, Any]:
        return {"record_id": self.record_id, "interval": self.interval.to_dict(),
                "provenance": asdict(self.provenance), "payload": self.payload.to_dict(),
                "parent_ids": list(self.parent_ids), "upstream_source_ids": list(self.upstream_source_ids),
                "supersedes_id": self.supersedes_id}

    def to_json(self) -> str:
        return canonical_json(self.to_dict())

    @property
    def fingerprint(self) -> str:
        """Fingerprint of the entire record, including its stable ID."""
        return content_fingerprint(self.to_dict())

    @property
    def content_identity(self) -> str:
        """Fingerprint of content and source metadata independent of record ID."""
        data = self.to_dict()
        del data["record_id"]
        del data["provenance"]["record_id"]
        return content_fingerprint(data)

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "CanonicalEvent":
        try:
            if not isinstance(data, Mapping) or set(data) != {"record_id", "interval", "provenance", "payload", "parent_ids", "upstream_source_ids", "supersedes_id"}:
                raise ValidationError("invalid event schema")
            return cls(data["record_id"], TimeInterval.from_dict(data["interval"]),
                       Provenance(**data["provenance"]), RecordValue.from_dict(data["payload"]),
                       tuple(data["parent_ids"]), tuple(data["upstream_source_ids"]), data["supersedes_id"])
        except (TypeError, KeyError) as error:
            raise ValidationError("invalid event schema") from error


def reconcile_events(events: list[CanonicalEvent]) -> tuple[CanonicalEvent, ...]:
    """Collapse identical replay, reject conflicting IDs and unresolved supersession."""
    known: dict[str, CanonicalEvent] = {}
    for event in events:
        if not isinstance(event, CanonicalEvent):
            raise ValidationError("expected CanonicalEvent")
        previous = known.get(event.record_id)
        if previous and previous.fingerprint != event.fingerprint:
            raise RecordConflictError("conflicting event ID: " + event.record_id)
        known[event.record_id] = event
    for event in known.values():
        if event.supersedes_id and event.supersedes_id not in known:
            raise ValidationError("unresolved supersedes ID: " + event.supersedes_id)
    _validate_supersession(known)
    return tuple(sorted(known.values(), key=lambda item: item.record_id))


def _validate_supersession(known: Mapping[str, Any]) -> None:
    completed = set()
    for record_id in known:
        current = record_id
        path = set()
        while current is not None and current not in completed:
            if current in path:
                raise ValidationError("supersession cycle")
            path.add(current)
            current = known[current].supersedes_id
        completed.update(path)
