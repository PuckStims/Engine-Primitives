from dataclasses import dataclass
from math import isfinite
from typing import Iterable
from engine_primitives.core import Provenance, ValidationError, nonempty, unit_interval

@dataclass(frozen=True)
class Observation:
    observation_id: str
    claim_id: str
    independence_group: str
    polarity: int
    intensity: float
    confidence: float
    relevance: float
    provenance: Provenance
    def __post_init__(self):
        for name in ("observation_id", "claim_id", "independence_group"):
            nonempty(getattr(self, name), name)
        if isinstance(self.polarity,bool) or self.polarity not in (-1, 1):
            raise ValidationError("polarity must be -1 or 1")
        for name in ("intensity", "confidence", "relevance"):
            unit_interval(getattr(self, name), name)
        if not isinstance(self.provenance, Provenance):
            raise ValidationError("provenance required")

@dataclass(frozen=True)
class ClaimEvidence:
    claim_id: str
    support_intensity: float
    opposition_intensity: float
    support_confidence: float
    opposition_confidence: float
    support_groups: tuple[str, ...]
    opposition_groups: tuple[str, ...]
    selected_ids: tuple[str, ...]
    supporting_ids: tuple[str, ...]
    opposing_ids: tuple[str, ...]
    suppressed_duplicate_ids: tuple[str, ...]
    all_ids: tuple[str, ...]
    method_versions: tuple[str, ...]
    observation_provenance: tuple[tuple[str, Provenance], ...]
    def __post_init__(self):
        nonempty(self.claim_id, "claim_id")
        for name in ("support_intensity", "opposition_intensity"):
            value = getattr(self, name)
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value) or value < 0:
                raise ValidationError(name + " must be finite and nonnegative")
        for name in ("support_confidence", "opposition_confidence"):
            unit_interval(getattr(self, name), name)

def synthesize(observations: Iterable[Observation], claim_id: str) -> ClaimEvidence:
    nonempty(claim_id, "claim_id")
    rows=list(observations)
    if any(not isinstance(o, Observation) for o in rows):
        raise ValidationError("observations must contain Observation records")
    ids=[o.observation_id for o in rows]
    if len(ids)!=len(set(ids)):
        raise ValidationError("observation IDs must be unique")
    rows=[o for o in rows if o.claim_id==claim_id]
    # One representative per independence group and polarity. Opposing evidence is not cancelled.
    chosen={}
    suppressed=[]
    for o in sorted(rows,key=lambda x:x.observation_id):
        key=(o.independence_group,o.polarity)
        previous=chosen.get(key)
        strength=o.intensity*o.relevance*o.confidence
        if previous is None or (strength,o.observation_id)>(previous.intensity*previous.relevance*previous.confidence,previous.observation_id):
            if previous is not None:suppressed.append(previous.observation_id)
            chosen[key]=o
        else:suppressed.append(o.observation_id)
    selected=list(chosen.values())
    # Keep zero-value records in the trace, but do not count them as affirmative
    # or opposing evidence, independent corroboration, or confidence.
    effective=[o for o in selected if o.intensity*o.relevance*o.confidence>0]
    def side(polarity):
        side_rows=[o for o in effective if o.polarity==polarity]
        intensity=sum(o.intensity*o.relevance for o in side_rows)
        confidence=1.0
        for o in side_rows:confidence*=1-o.confidence
        return intensity,1-confidence,tuple(sorted({o.independence_group for o in side_rows}))
    si,sc,sg=side(1);oi,oc,og=side(-1)
    return ClaimEvidence(claim_id,si,oi,sc,oc,sg,og,
        tuple(sorted(o.observation_id for o in selected)),
        tuple(sorted(o.observation_id for o in effective if o.polarity==1)),
        tuple(sorted(o.observation_id for o in effective if o.polarity==-1)),
        tuple(sorted(suppressed)),
        tuple(sorted(o.observation_id for o in rows)),
        tuple(sorted({o.provenance.method_id+"@"+o.provenance.method_version for o in rows})),
        tuple((o.observation_id,o.provenance) for o in sorted(rows,key=lambda x:x.observation_id)))
