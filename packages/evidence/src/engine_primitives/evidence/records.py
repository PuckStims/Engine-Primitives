"""Typed evidence without assumed source independence or calibrated confidence."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from enum import Enum
from typing import Any, Mapping

from engine_primitives.core import (Provenance, RecordConflictError, RecordValue, TimeInterval,
                                    ValidationError, ValueState, canonical_json, content_fingerprint,
                                    nonempty, unit_interval)
from engine_primitives.core.records import _validate_supersession
from .synthesis import Observation


class Polarity(str, Enum):
    SUPPORT = "support"
    OPPOSE = "oppose"
    NEUTRAL = "neutral"


@dataclass(frozen=True)
class EvidenceRecord:
    record_id: str
    claim_id: str
    interval: TimeInterval
    provenance: Provenance
    payload: RecordValue
    polarity: Polarity
    magnitude: float | None
    relevance: float | None
    confidence: float | None
    event_id: str | None = None
    parent_ids: tuple[str, ...] = ()
    upstream_source_ids: tuple[str, ...] = ()
    supersedes_id: str | None = None

    def __post_init__(self):
        nonempty(self.record_id, "record_id")
        nonempty(self.claim_id, "claim_id")
        if not isinstance(self.interval, TimeInterval) or not isinstance(self.provenance, Provenance) or not isinstance(self.payload, RecordValue):
            raise ValidationError("interval, provenance and payload required")
        if self.provenance.record_id != self.record_id:
            raise ValidationError("provenance record ID mismatch")
        if not isinstance(self.polarity, Polarity):
            raise ValidationError("invalid polarity")
        for name in ("magnitude", "relevance", "confidence"):
            value = getattr(self, name)
            if value is not None:
                unit_interval(value, name)
        if self.payload.state in (ValueState.MISSING, ValueState.UNAVAILABLE) and any(getattr(self, n) is not None for n in ("magnitude", "relevance", "confidence")):
            raise ValidationError("unavailable evidence cannot have numeric measures")
        if self.payload.state == ValueState.NEUTRAL and self.polarity != Polarity.NEUTRAL:
            raise ValidationError("neutral payload requires neutral polarity")
        for name in ("parent_ids", "upstream_source_ids"):
            values = getattr(self, name)
            if not isinstance(values, tuple) or len(values) != len(set(values)) or any(not isinstance(v, str) or not v.strip() for v in values):
                raise ValidationError("invalid " + name)
            object.__setattr__(self, name, tuple(sorted(values)))
        for name in ("event_id", "supersedes_id"):
            value = getattr(self, name)
            if value is not None:
                nonempty(value, name)
        if self.record_id in self.parent_ids or self.supersedes_id == self.record_id:
            raise ValidationError("self-reference")

    def to_dict(self) -> dict[str, Any]:
        return {"record_id": self.record_id, "claim_id": self.claim_id,
                "interval": self.interval.to_dict(), "provenance": asdict(self.provenance),
                "payload": self.payload.to_dict(), "polarity": self.polarity.value,
                "magnitude": self.magnitude, "relevance": self.relevance, "confidence": self.confidence,
                "event_id": self.event_id, "parent_ids": list(self.parent_ids),
                "upstream_source_ids": list(self.upstream_source_ids), "supersedes_id": self.supersedes_id}

    def to_json(self) -> str:
        return canonical_json(self.to_dict())

    @property
    def fingerprint(self) -> str:
        """Fingerprint of the entire record, including its stable ID."""
        return content_fingerprint(self.to_dict())

    @property
    def content_identity(self) -> str:
        data = self.to_dict()
        del data["record_id"]
        del data["provenance"]["record_id"]
        return content_fingerprint(data)

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "EvidenceRecord":
        try:
            if not isinstance(data, Mapping) or set(data) != {"record_id", "claim_id", "interval", "provenance", "payload", "polarity", "magnitude", "relevance", "confidence", "event_id", "parent_ids", "upstream_source_ids", "supersedes_id"}:
                raise ValidationError("invalid evidence schema")
            return cls(data["record_id"], data["claim_id"], TimeInterval.from_dict(data["interval"]),
                       Provenance(**data["provenance"]), RecordValue.from_dict(data["payload"]),
                       Polarity(data["polarity"]), data["magnitude"], data["relevance"], data["confidence"],
                       data["event_id"], tuple(data["parent_ids"]), tuple(data["upstream_source_ids"]),
                       data["supersedes_id"])
        except (ValueError, TypeError, KeyError) as error:
            raise ValidationError("invalid evidence schema") from error


def reconcile_evidence(records: list[EvidenceRecord]) -> tuple[EvidenceRecord, ...]:
    known: dict[str, EvidenceRecord] = {}
    for record in records:
        if not isinstance(record, EvidenceRecord):
            raise ValidationError("expected EvidenceRecord")
        previous = known.get(record.record_id)
        if previous and previous.fingerprint != record.fingerprint:
            raise RecordConflictError("conflicting evidence ID: " + record.record_id)
        known[record.record_id] = record
    for record in known.values():
        if record.supersedes_id and record.supersedes_id not in known:
            raise ValidationError("unresolved supersedes ID: " + record.supersedes_id)
    _validate_supersession(known)
    return tuple(sorted(known.values(), key=lambda row: row.record_id))


def to_observation(record: EvidenceRecord, independence_group: str) -> Observation:
    """Explicit adapter; callers must establish the group from outside this schema."""
    nonempty(independence_group, "independence_group")
    if record.payload.state != ValueState.PRESENT or record.polarity == Polarity.NEUTRAL:
        raise ValidationError("record is not affirmative or opposing evidence")
    if any(getattr(record, name) is None for name in ("magnitude", "relevance", "confidence")):
        raise ValidationError("missing numeric evidence measure")
    return Observation(record.record_id, record.claim_id, independence_group,
                       1 if record.polarity == Polarity.SUPPORT else -1,
                       record.magnitude, record.confidence, record.relevance, record.provenance)
