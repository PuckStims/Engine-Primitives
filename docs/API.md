# Public API

Imports use the engine_primitives namespace. All packages target Python 3.11+.

| Package | Public exports | Direct dependencies |
| --- | --- | --- |
| core | Provenance, MethodologyProfile, ValidationError, ComputationError, unit_interval, nonempty | none |
| relations | cyclic_distance, relation_matches, connected_components | core |
| evidence | Observation, ClaimEvidence, synthesize | core |
| temporal | TemporalSignal, DayState, Episode, build_series, detect_episodes | core |
| criteria | Candidate, Criterion, RankedCandidate, rank | core |
| governance | ClaimPolicy, Eligibility, evaluate_claim | core, evidence |
| composition | SemanticUnit, NarrativePlan, plan_narrative, realize | core, governance |
| agent | AgentState, AgentEvent, apply_event, save_state, load_state | core |
| demos | CLI entry point engine-primitives-demo | all components |

Inputs are typed dataclasses or explicit scalar arguments. ValidationError is raised for invalid records, duplicate identifiers, invalid intervals, and unsupported policy values as documented by each function. Empty evidence is represented explicitly; it does not become affirmative evidence. The caller owns domain meaning and method calibration.

The component documentation in specifications/ describes current behavior and deferred contracts. MECHANISM_REGISTRY.json is a machine-readable maturity and disposition catalog.
