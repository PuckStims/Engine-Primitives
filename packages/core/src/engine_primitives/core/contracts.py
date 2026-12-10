from dataclasses import dataclass, field
from math import isfinite
from typing import Mapping, Any

class ValidationError(ValueError):
    pass

class ComputationError(RuntimeError):
    pass

def nonempty(value: str, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError(name + " must be a nonempty string")
    return value

def unit_interval(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value) or not 0 <= value <= 1:
        raise ValidationError(name + " must be finite in [0, 1]")
    return float(value)

@dataclass(frozen=True)
class Provenance:
    source_id: str
    method_id: str
    method_version: str
    record_id: str
    def __post_init__(self):
        for name in ("source_id", "method_id", "method_version", "record_id"):
            nonempty(getattr(self, name), name)

@dataclass(frozen=True)
class MethodologyProfile:
    name: str
    version: str
    parameters: Mapping[str, Any] = field(default_factory=dict)
    def __post_init__(self):
        nonempty(self.name, "profile.name")
        nonempty(self.version, "profile.version")
        if not isinstance(self.parameters, Mapping):
            raise ValidationError("profile.parameters must be a mapping")
        from .codec import freeze_json
        object.__setattr__(self, "parameters", freeze_json(self.parameters, "profile.parameters"))

    @property
    def identity(self) -> str:
        """Computational rule identity, independent of package release version."""
        return self.name + "@" + self.version

    @property
    def fingerprint(self) -> str:
        from .codec import content_fingerprint
        return content_fingerprint(self.to_dict())

    def to_dict(self) -> dict[str, Any]:
        from .codec import json_value
        return {"name": self.name, "version": self.version,
                "parameters": json_value(self.parameters)}

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "MethodologyProfile":
        if not isinstance(data, Mapping) or set(data) != {"name", "version", "parameters"}:
            raise ValidationError("invalid methodology profile schema")
        return cls(data["name"], data["version"], data["parameters"])
