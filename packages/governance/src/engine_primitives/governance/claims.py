from dataclasses import dataclass
from math import isfinite
from engine_primitives.core import MethodologyProfile, ValidationError, unit_interval
from engine_primitives.evidence import ClaimEvidence

@dataclass(frozen=True)
class ClaimPolicy:
    profile: MethodologyProfile
    minimum_independent_support: int
    minimum_support_confidence: float
    maximum_opposition_intensity: float
    missing_behavior: str = "reject"
    def __post_init__(self):
        if not isinstance(self.profile,MethodologyProfile):raise ValidationError("profile required")
        if isinstance(self.minimum_independent_support,bool) or not isinstance(self.minimum_independent_support,int) or self.minimum_independent_support<1:raise ValidationError("minimum groups must be positive")
        unit_interval(self.minimum_support_confidence,"minimum_support_confidence")
        if isinstance(self.maximum_opposition_intensity,bool) or not isinstance(self.maximum_opposition_intensity,(int,float)) or not isfinite(self.maximum_opposition_intensity) or self.maximum_opposition_intensity<0:raise ValidationError("maximum opposition must be nonnegative")
        if self.missing_behavior not in ("reject","review"):raise ValidationError("unknown missing behavior")

@dataclass(frozen=True)
class Eligibility:
    claim_id: str
    allowed: bool
    state: str
    reasons: tuple[str,...]
    profile_name: str
    profile_version: str
    supporting_ids: tuple[str,...]
    suppressed_ids: tuple[str,...]

def evaluate_claim(evidence: ClaimEvidence|None, claim_id: str, policy: ClaimPolicy) -> Eligibility:
    if not isinstance(policy,ClaimPolicy):raise ValidationError("policy required")
    if evidence is None:
        state="REVIEW" if policy.missing_behavior=="review" else "REJECT"
        return Eligibility(claim_id,False,state,("missing_evidence",),policy.profile.name,policy.profile.version,(),())
    if evidence.claim_id!=claim_id:raise ValidationError("claim ID mismatch")
    reasons=[]
    if evidence.support_intensity<=0:reasons.append("no_positive_support")
    if len(evidence.support_groups)<policy.minimum_independent_support:reasons.append("insufficient_independent_support")
    if evidence.support_confidence<policy.minimum_support_confidence:reasons.append("low_support_confidence")
    if evidence.opposition_intensity>policy.maximum_opposition_intensity:reasons.append("material_opposition")
    if not evidence.support_groups:reasons.append("no_support")
    allowed=not reasons
    return Eligibility(claim_id,allowed,"ALLOW" if allowed else "REJECT",tuple(reasons),
                       policy.profile.name,policy.profile.version,evidence.supporting_ids,evidence.suppressed_duplicate_ids)
