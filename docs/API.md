# Public API

Imports use the engine_primitives namespace. All packages target Python 3.11+.

| Package | Public exports | Direct dependencies |
| --- | --- | --- |
| core | Provenance, MethodologyProfile, ValidationError, ComputationError, unit_interval, nonempty, freeze_json, canonical_json, content_fingerprint, ValueState, RecordValue, TimeInterval, CanonicalEvent, RecordConflictError, reconcile_events | none |
| relations | cyclic_distance, relation_matches, connected_components, DirectedNode, DirectedEdge, DirectedGraph, GraphConflictError, GraphCycleError | core |
| evidence | Observation, ClaimEvidence, synthesize, Polarity, EvidenceRecord, reconcile_evidence, to_observation, shared_origin_components | core, relations |
| temporal | TemporalSignal, DayState, Episode, build_series, detect_episodes | core |
| criteria | Candidate, Criterion, RankedCandidate, rank | core |
| governance | ClaimPolicy, Eligibility, evaluate_claim | core, evidence |
| rules | Predicate, Rule, RuleTable, RuleTrace, RuleResult, RuleConflictError | core |
| composition | SemanticUnit, NarrativePlan, plan_narrative, realize | core, governance |
| agent | AgentState, AgentEvent, EventConflictError, StateMigrationError, apply_event, save_state, load_state | core |
| demos | CLI entry point engine-primitives-demo | all components |

Inputs are typed dataclasses or explicit scalar arguments. ValidationError is raised for invalid records, duplicate identifiers, invalid intervals, and unsupported policy values as documented by each function. Empty evidence is represented explicitly; it does not become affirmative evidence. The caller owns domain meaning and method calibration.

The component documentation in specifications/ describes current behavior and deferred contracts. MECHANISM_REGISTRY.json is a machine-readable maturity and disposition catalog.

See PUBLIC_CONTRACTS.md for Directive 007 record, graph, rule, replay and serialization contracts.
