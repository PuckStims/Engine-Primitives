from dataclasses import dataclass
import random
from typing import Iterable,Mapping
from engine_primitives.core import ValidationError, nonempty
from engine_primitives.governance import Eligibility

@dataclass(frozen=True)
class SemanticUnit:
    unit_id: str
    claim_id: str
    priority: int
    variants: tuple[str,...]
    def __post_init__(self):
        nonempty(self.unit_id,"unit_id");nonempty(self.claim_id,"claim_id")
        if not self.variants or any(not isinstance(x,str) or not x.strip() for x in self.variants):
            raise ValidationError("nonempty variants required")

@dataclass(frozen=True)
class NarrativePlan:
    selected_unit_ids: tuple[str,...]
    withheld_unit_ids: tuple[str,...]
    claim_ids: tuple[str,...]
    supporting_ids: tuple[str,...]
    seed: int

def plan_narrative(units: Iterable[SemanticUnit], eligibility: Mapping[str,Eligibility], seed: int) -> NarrativePlan:
    if isinstance(seed,bool) or not isinstance(seed,int):raise ValidationError("explicit integer seed required")
    rows=list(units)
    if len({u.unit_id for u in rows})!=len(rows):raise ValidationError("duplicate unit IDs")
    if any(not isinstance(u,SemanticUnit) for u in rows):raise ValidationError("invalid unit")
    ordered=sorted(rows,key=lambda x:(-x.priority,x.unit_id))
    yes=[];no=[]
    for u in ordered:
        gate=eligibility.get(u.claim_id)
        if gate is not None and gate.allowed:yes.append(u)
        else:no.append(u)
    return NarrativePlan(tuple(u.unit_id for u in yes),tuple(u.unit_id for u in no),
        tuple(u.claim_id for u in yes),
        tuple(sorted({v for u in yes for v in eligibility[u.claim_id].supporting_ids})),seed)

def realize(plan: NarrativePlan, units: Iterable[SemanticUnit]) -> str:
    mapping={u.unit_id:u for u in units}
    if any(i not in mapping for i in plan.selected_unit_ids):raise ValidationError("plan refers to missing unit")
    rng=random.Random(plan.seed)
    return " ".join(rng.choice(mapping[i].variants) for i in plan.selected_unit_ids)
