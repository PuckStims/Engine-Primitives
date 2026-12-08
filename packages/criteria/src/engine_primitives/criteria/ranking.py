from dataclasses import dataclass
from math import isfinite
from typing import Mapping,Iterable
from engine_primitives.core import Provenance, ValidationError, nonempty

@dataclass(frozen=True)
class Criterion:
    key: str
    weight: float
    direction: str = "higher"
    def __post_init__(self):
        nonempty(self.key,"key")
        if isinstance(self.weight,bool) or not isinstance(self.weight,(int,float)) or not isfinite(self.weight) or self.weight<=0:raise ValidationError("weight must be positive finite")
        if self.direction not in ("higher","lower"):raise ValidationError("direction must be higher or lower")

@dataclass(frozen=True)
class Candidate:
    candidate_id: str
    metrics: Mapping[str,float|None]
    provenance: Provenance
    def __post_init__(self):
        nonempty(self.candidate_id,"candidate_id")
        if not isinstance(self.metrics,Mapping):raise ValidationError("metrics must be a mapping")
        for v in self.metrics.values():
            if v is not None and (isinstance(v,bool) or not isinstance(v,(int,float)) or not isfinite(v)):
                raise ValidationError("metrics must be finite numbers or None")
        if not isinstance(self.provenance,Provenance):raise ValidationError("provenance required")

@dataclass(frozen=True)
class RankedCandidate:
    candidate_id: str
    overall: float
    raw_metrics: Mapping[str,float]
    normalized_metrics: Mapping[str,float]
    pool_ids: tuple[str,...]
    provenance: Provenance

def rank(candidates: Iterable[Candidate], criteria: Iterable[Criterion],
         missing_policy: str="error") -> tuple[RankedCandidate,...]:
    rows=list(candidates);rules=list(criteria)
    if missing_policy not in ("error","skip_candidate"):raise ValidationError("unknown missing policy")
    if any(not isinstance(c,Candidate) for c in rows) or any(not isinstance(c,Criterion) for c in rules):
        raise ValidationError("invalid candidate or criterion")
    if not rules or len({c.key for c in rules})!=len(rules):raise ValidationError("criteria must be nonempty and unique")
    if len({c.candidate_id for c in rows})!=len(rows):raise ValidationError("duplicate candidate ID")
    missing=[(c.candidate_id,r.key) for c in rows for r in rules if c.metrics.get(r.key) is None]
    if missing and missing_policy=="error":raise ValidationError("missing metrics: "+repr(missing))
    if missing:rows=[c for c in rows if all(c.metrics.get(r.key) is not None for r in rules)]
    if not rows:return ()
    pool=tuple(sorted(c.candidate_id for c in rows))
    norm={}
    for rule in rules:
        values=sorted(float(c.metrics[rule.key]) for c in rows)
        n=len(values)
        for c in rows:
            v=float(c.metrics[rule.key])
            low=next(i for i,x in enumerate(values) if x==v)
            high=n-1-next(i for i,x in enumerate(reversed(values)) if x==v)
            p=0.5 if n==1 else ((low+high)/2)/(n-1)
            norm[(c.candidate_id,rule.key)]=p if rule.direction=="higher" else 1-p
    denom=sum(r.weight for r in rules)
    result=[]
    for c in rows:
        parts={r.key:norm[(c.candidate_id,r.key)] for r in rules}
        score=sum(parts[r.key]*r.weight for r in rules)/denom
        result.append(RankedCandidate(c.candidate_id,score,{r.key:float(c.metrics[r.key]) for r in rules},parts,pool,c.provenance))
    return tuple(sorted(result,key=lambda x:(-x.overall,x.candidate_id)))
