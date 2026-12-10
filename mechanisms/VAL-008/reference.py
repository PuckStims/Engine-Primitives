"""Standalone recursive vocabulary inspection for structured records.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved.
No open-source license has been granted.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Any


@dataclass(frozen=True)
class VocabularyPolicy:
    terms: tuple[str, ...]
    scan_keys: bool = False
    case_sensitive: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.terms, tuple) or not self.terms:
            raise ValueError("terms must be a nonempty tuple")
        if not isinstance(self.scan_keys, bool) or not isinstance(self.case_sensitive, bool):
            raise ValueError("scan_keys and case_sensitive must be boolean")
        if any(not isinstance(term, str) or not term.strip() for term in self.terms):
            raise ValueError("terms must be nonempty strings")
        normalized = [term if self.case_sensitive else term.casefold() for term in self.terms]
        if len(normalized) != len(set(normalized)):
            raise ValueError("duplicate vocabulary term")
        object.__setattr__(self, "terms", tuple(sorted(self.terms, key=lambda term: (term.casefold(), term))))


@dataclass(frozen=True)
class Violation:
    path: tuple[str | int, ...]
    term: str
    field: str


@dataclass(frozen=True)
class ScanResult:
    violations: tuple[Violation, ...]

    @property
    def allowed(self) -> bool:
        return not self.violations


class VocabularyViolation(ValueError):
    def __init__(self, violations: tuple[Violation, ...]):
        self.violations = violations
        super().__init__(f"structured record contains {len(violations)} vocabulary violation(s)")


def inspect_record(value: Any, policy: VocabularyPolicy) -> ScanResult:
    """Inspect JSON-like values; return paths and matching terms without excerpts."""
    if not isinstance(policy, VocabularyPolicy):
        raise ValueError("VocabularyPolicy required")
    findings: list[Violation] = []
    active: set[int] = set()

    def check_string(text: str, path: tuple[str | int, ...], field: str) -> None:
        searchable = text if policy.case_sensitive else text.casefold()
        for term in policy.terms:
            needle = term if policy.case_sensitive else term.casefold()
            if needle in searchable:
                findings.append(Violation(path, term, field))

    def walk(node: Any, path: tuple[str | int, ...]) -> None:
        if node is None or isinstance(node, bool) or isinstance(node, int):
            return
        if isinstance(node, float):
            if not isfinite(node):
                raise ValueError("nonfinite number at " + repr(path))
            return
        if isinstance(node, str):
            check_string(node, path, "value")
            return
        if isinstance(node, (dict, list, tuple)):
            if id(node) in active:
                raise ValueError("cyclic structured record at " + repr(path))
            active.add(id(node))
            try:
                if isinstance(node, dict):
                    if any(not isinstance(key, str) for key in node):
                        raise ValueError("structured record keys must be strings")
                    for key in sorted(node):
                        if policy.scan_keys:
                            check_string(key, path + (key,), "key")
                        walk(node[key], path + (key,))
                else:
                    for index, item in enumerate(node):
                        walk(item, path + (index,))
            finally:
                active.remove(id(node))
            return
        raise ValueError("unsupported structured record value at " + repr(path))

    walk(value, ())
    return ScanResult(tuple(findings))


def enforce_record(value: Any, policy: VocabularyPolicy) -> None:
    """Fail closed with typed, path-only violations."""
    result = inspect_record(value, policy)
    if not result.allowed:
        raise VocabularyViolation(result.violations)
