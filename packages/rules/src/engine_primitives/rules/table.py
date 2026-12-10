"""Declarative predicates and versioned rule tables; no dynamic code execution."""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Any, Mapping

from engine_primitives.core import (ValidationError, canonical_json, content_fingerprint,
                                    freeze_json, json_value, nonempty)


class RuleConflictError(ValidationError):
    pass


_OPS = frozenset({"eq", "ne", "lt", "le", "gt", "ge", "in", "exists"})
_UNKNOWN = object()


@dataclass(frozen=True)
class Predicate:
    scope: str
    field: str
    operator: str
    operand: Any = None

    def __post_init__(self):
        if self.scope not in ("feature", "context"):
            raise ValidationError("predicate scope must be feature or context")
        nonempty(self.field, "field")
        if self.operator not in _OPS:
            raise ValidationError("unsupported predicate operator")
        if self.operator == "exists":
            if not isinstance(self.operand, bool):
                raise ValidationError("exists operand must be boolean")
        elif self.operator == "in":
            if not isinstance(self.operand, (tuple, list)) or not self.operand:
                raise ValidationError("in operand must be a nonempty sequence")
        elif self.operand is None:
            raise ValidationError("predicate operand required")
        object.__setattr__(self, "operand", freeze_json(self.operand))

    def to_dict(self) -> dict[str, Any]:
        return {"scope": self.scope, "field": self.field,
                "operator": self.operator, "operand": json_value(self.operand)}

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Predicate":
        if not isinstance(data, Mapping) or set(data) != {"scope", "field", "operator", "operand"}:
            raise ValidationError("invalid predicate schema")
        return cls(**data)

    def evaluate(self, features: Mapping[str, Any], context: Mapping[str, Any]) -> bool | None:
        source = features if self.scope == "feature" else context
        value = source.get(self.field, _UNKNOWN)
        if self.operator == "exists":
            return (value is not _UNKNOWN) == self.operand
        if value is _UNKNOWN or value is None:
            return None
        if self.operator == "eq":
            return value == self.operand
        if self.operator == "ne":
            return value != self.operand
        if self.operator == "in":
            return value in self.operand
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
            raise ValidationError("ordered predicate requires finite numeric input")
        if isinstance(self.operand, bool) or not isinstance(self.operand, (int, float)):
            raise ValidationError("ordered predicate requires numeric operand")
        if self.operator == "lt":
            return value < self.operand
        if self.operator == "le":
            return value <= self.operand
        if self.operator == "gt":
            return value > self.operand
        return value >= self.operand


@dataclass(frozen=True)
class Rule:
    rule_id: str
    label: str
    priority: int
    weight: float
    guards: tuple[Predicate, ...] = ()
    conditions: tuple[Predicate, ...] = ()
    enabled: bool = True
    eligibility: tuple[Predicate, ...] = ()
    applicability: tuple[Predicate, ...] = ()

    def __post_init__(self):
        nonempty(self.rule_id, "rule_id")
        nonempty(self.label, "label")
        if isinstance(self.priority, bool) or not isinstance(self.priority, int):
            raise ValidationError("priority must be integer")
        if isinstance(self.weight, bool) or not isinstance(self.weight, (int, float)) or not isfinite(self.weight):
            raise ValidationError("weight must be finite")
        if not isinstance(self.enabled, bool):
            raise ValidationError("enabled must be boolean")
        for name in ("guards", "conditions", "eligibility", "applicability"):
            value = getattr(self, name)
            if not isinstance(value, tuple) or any(not isinstance(x, Predicate) for x in value):
                raise ValidationError(name + " must contain Predicates")
        if any(predicate.scope != "context" for predicate in self.guards):
            raise ValidationError("guards must use context scope")

    def to_dict(self) -> dict[str, Any]:
        return {"rule_id": self.rule_id, "label": self.label, "priority": self.priority,
                "weight": self.weight, "guards": [p.to_dict() for p in self.guards],
                "conditions": [p.to_dict() for p in self.conditions], "enabled": self.enabled,
                "eligibility": [p.to_dict() for p in self.eligibility],
                "applicability": [p.to_dict() for p in self.applicability]}

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "Rule":
        try:
            required = {"rule_id", "label", "priority", "weight", "guards", "conditions", "enabled"}
            if not isinstance(data, Mapping) or not required <= set(data) or set(data) - required - {"eligibility", "applicability"}:
                raise ValidationError("invalid rule schema")
            return cls(data["rule_id"], data["label"], data["priority"], data["weight"],
                       tuple(Predicate.from_dict(p) for p in data["guards"]),
                       tuple(Predicate.from_dict(p) for p in data["conditions"]), data["enabled"],
                       tuple(Predicate.from_dict(p) for p in data.get("eligibility", ())),
                       tuple(Predicate.from_dict(p) for p in data.get("applicability", ())))
        except (TypeError, KeyError) as error:
            raise ValidationError("invalid rule schema") from error


@dataclass(frozen=True)
class RuleTrace:
    rule_id: str
    status: str
    reason: str
    contribution: float = 0.0


@dataclass(frozen=True)
class RuleResult:
    selected_label: str | None
    scores: tuple[tuple[str, float], ...]
    raw_scores: tuple[tuple[str, float], ...]
    score_bounds: tuple[float, float]
    matched_ids: tuple[str, ...]
    unmatched_ids: tuple[str, ...]
    withheld_ids: tuple[str, ...]
    trace: tuple[RuleTrace, ...]
    table_fingerprint: str


@dataclass(frozen=True)
class RuleTable:
    name: str
    version: str
    rules: tuple[Rule, ...]
    score_min: float = 0.0
    score_max: float = 1.0
    unknown_policy: str = "withhold"
    conflict_policy: str = "error"
    tie_order: tuple[str, ...] = ()

    def __post_init__(self):
        nonempty(self.name, "name")
        nonempty(self.version, "version")
        if not isinstance(self.rules, tuple) or any(not isinstance(x, Rule) for x in self.rules):
            raise ValidationError("rules must be a tuple of Rule")
        ids = [rule.rule_id for rule in self.rules]
        if len(ids) != len(set(ids)):
            raise RuleConflictError("duplicate rule ID")
        if self.unknown_policy not in ("withhold", "reject", "unmatched"):
            raise ValidationError("invalid unknown policy")
        if self.conflict_policy not in ("error", "priority", "tie_order"):
            raise ValidationError("invalid conflict policy")
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not isfinite(x) for x in (self.score_min, self.score_max)) or self.score_max < self.score_min:
            raise ValidationError("invalid score bounds")
        if len(self.tie_order) != len(set(self.tie_order)) or any(not isinstance(x, str) or not x for x in self.tie_order):
            raise ValidationError("invalid tie order")

    def to_dict(self) -> dict[str, Any]:
        return {"name": self.name, "version": self.version,
                "rules": [rule.to_dict() for rule in sorted(self.rules, key=lambda row: row.rule_id)],
                "score_min": self.score_min, "score_max": self.score_max,
                "unknown_policy": self.unknown_policy, "conflict_policy": self.conflict_policy,
                "tie_order": list(self.tie_order)}

    def to_json(self) -> str:
        return canonical_json(self.to_dict())

    @property
    def fingerprint(self) -> str:
        return content_fingerprint(self.to_dict())

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "RuleTable":
        try:
            if not isinstance(data, Mapping) or set(data) != {"name", "version", "rules", "score_min", "score_max", "unknown_policy", "conflict_policy", "tie_order"}:
                raise ValidationError("invalid rule-table schema")
            return cls(data["name"], data["version"], tuple(Rule.from_dict(row) for row in data["rules"]),
                       data["score_min"], data["score_max"], data["unknown_policy"],
                       data["conflict_policy"], tuple(data["tie_order"]))
        except (TypeError, KeyError) as error:
            raise ValidationError("invalid rule-table schema") from error

    def evaluate(self, features: Mapping[str, Any], context: Mapping[str, Any]) -> RuleResult:
        if not isinstance(features, Mapping) or not isinstance(context, Mapping):
            raise ValidationError("features and context must be mappings")
        freeze_json(features)
        freeze_json(context)
        trace: list[RuleTrace] = []
        matched: list[Rule] = []
        for rule in sorted(self.rules, key=lambda row: (-row.priority, row.rule_id)):
            if not rule.enabled:
                trace.append(RuleTrace(rule.rule_id, "unmatched", "disabled"))
                continue
            failed = None
            for stage, predicates in (("eligibility", rule.eligibility), ("context", rule.guards),
                                      ("applicability", rule.applicability), ("conditions", rule.conditions)):
                outcomes = tuple(predicate.evaluate(features, context) for predicate in predicates)
                if False in outcomes:
                    status = "withheld" if stage == "eligibility" else "unmatched"
                    failed = RuleTrace(rule.rule_id, status, stage + "_false")
                    break
                if None in outcomes:
                    if self.unknown_policy == "reject":
                        raise ValidationError("unknown input for rule: " + rule.rule_id)
                    status = "withheld" if self.unknown_policy == "withhold" else "unmatched"
                    failed = RuleTrace(rule.rule_id, status, stage + "_unknown")
                    break
            if failed is not None:
                trace.append(failed)
            else:
                matched.append(rule)
                trace.append(RuleTrace(rule.rule_id, "matched", "all_predicates_true", float(rule.weight)))
        raw_scores: dict[str, float] = {}
        for rule in matched:
            raw_scores[rule.label] = raw_scores.get(rule.label, 0.0) + rule.weight
            if not isfinite(raw_scores[rule.label]):
                raise ValidationError("rule score overflow")
        scores = {label: min(self.score_max, max(self.score_min, value)) for label, value in raw_scores.items()}
        selected: str | None = None
        if matched:
            maximum = max(scores.values())
            contenders = [label for label, score in scores.items() if score == maximum]
            if len(contenders) == 1:
                selected = contenders[0]
            elif self.conflict_policy == "error":
                raise RuleConflictError("equal scores for conflicting labels")
            elif self.conflict_policy == "priority":
                best = max(rule.priority for rule in matched if rule.label in contenders)
                winners = sorted({rule.label for rule in matched if rule.priority == best and rule.label in contenders})
                if len(winners) != 1:
                    raise RuleConflictError("unresolved priority tie")
                selected = winners[0]
            else:
                order = {label: index for index, label in enumerate(self.tie_order)}
                if any(label not in order for label in contenders):
                    raise RuleConflictError("tie order does not cover contenders")
                selected = min(contenders, key=lambda label: order[label])
        return RuleResult(selected, tuple(sorted(scores.items())), tuple(sorted(raw_scores.items())),
                          (float(self.score_min), float(self.score_max)),
                          tuple(row.rule_id for row in trace if row.status == "matched"),
                          tuple(row.rule_id for row in trace if row.status == "unmatched"),
                          tuple(row.rule_id for row in trace if row.status == "withheld"),
                          tuple(trace), self.fingerprint)
