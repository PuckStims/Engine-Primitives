"""Deterministic, finite JSON values for local computational contracts."""

from __future__ import annotations

from hashlib import sha256
import json
from math import isfinite
from types import MappingProxyType
from typing import Any, Mapping

from .contracts import ValidationError


def freeze_json(value: Any, path: str = "value", _seen: set[int] | None = None) -> Any:
    """Copy JSON-like data into nested immutable values.

    Mappings become read-only mappings and arrays become tuples. Object keys
    must be nonempty strings. Nonfinite numbers and unsupported objects fail.
    """
    if _seen is None:
        _seen = set()
    if value is None or isinstance(value, (bool, str)):
        return value
    if isinstance(value, int) and not isinstance(value, bool):
        return value
    if isinstance(value, float):
        if not isfinite(value):
            raise ValidationError(path + " must be finite")
        return value
    if isinstance(value, Mapping):
        if id(value) in _seen:
            raise ValidationError(path + " contains a cycle")
        if any(not isinstance(key, str) or not key for key in value):
            raise ValidationError(path + " keys must be nonempty strings")
        _seen.add(id(value))
        try:
            return MappingProxyType({
                key: freeze_json(value[key], path + "." + key, _seen)
                for key in sorted(value)
            })
        finally:
            _seen.remove(id(value))
    if isinstance(value, (tuple, list)):
        if id(value) in _seen:
            raise ValidationError(path + " contains a cycle")
        _seen.add(id(value))
        try:
            return tuple(freeze_json(item, path + "[]", _seen) for item in value)
        finally:
            _seen.remove(id(value))
    raise ValidationError(path + " is not a supported JSON value")


def json_value(value: Any) -> Any:
    """Return a mutable JSON-compatible copy of a frozen value."""
    if isinstance(value, Mapping):
        return {key: json_value(value[key]) for key in sorted(value)}
    if isinstance(value, (list, tuple)):
        return [json_value(item) for item in value]
    return value


def canonical_json(value: Any) -> str:
    frozen = freeze_json(value)
    return json.dumps(json_value(frozen), sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False)


def content_fingerprint(value: Any) -> str:
    return sha256(canonical_json(value).encode("utf-8")).hexdigest()
