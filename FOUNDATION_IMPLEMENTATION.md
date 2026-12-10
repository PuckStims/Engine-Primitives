# Directive 007 foundation implementation

Baseline: Git `30019111210ea9e172db7f453033a660b6715479`, clean working tree, nine independent packages, 23 tests (20 ordinary passes and three expected failures), seven synthetic demos. Source test runner and local build system are standard-library-first. Prior Directive 006 audit evidence remains in the repository. All software and documentation changes were made in this independent workspace.

Baseline public exports were: Core `Provenance`, `MethodologyProfile`, validation helpers; Relations `cyclic_distance`, `relation_matches`, `connected_components`; Evidence `Observation`, `ClaimEvidence`, `synthesize`; Temporal `TemporalSignal`, `DayState`, `Episode`, `build_series`, `detect_episodes`; Criteria `Candidate`, `Criterion`, `RankedCandidate`, `rank`; Governance `ClaimPolicy`, `Eligibility`, `evaluate_claim`; Composition `SemanticUnit`, `NarrativePlan`, `plan_narrative`, `realize`; Agent `AgentState`, `AgentEvent`, `apply_event`, `save_state`, `load_state`; Demos CLI. The three expected failures were zero-strength claim support, mutable methodology parameters, and conflicting replayed agent events. All three assertions are now ordinary passing tests without weakening them.

## Delivered behavior and fidelity

Exact file and line locations, test names, and remaining requirements are recorded per ID in `IMPLEMENTATION_FIDELITY.json` and `MECHANISM_REGISTRY.json`.

| ID | Maturity after this directive | Executable symbols | Target-behavior test | Remaining target limit |
| --- | --- | --- | --- | --- |
| FND-005 | Implemented | `core.contracts.MethodologyProfile`, `core.codec.freeze_json`, `core.codec.content_fingerprint` | `P0RegressionTests.test_nested_profile_snapshot_fingerprint_and_schema` | Caller governs meaningful methodology versioning. |
| CRT-007 | Partially implemented | `governance.claims.evaluate_claim`, `evidence.synthesis.synthesize` | `KnownDefectContracts.test_zero_strength_support_is_ineligible`, `P0RegressionTests.test_zero_relevance_mixed_opposition_and_missing` | No persistent attempt ledger. |
| STA-004 | Partially implemented | `agent.state.AgentEvent`, `AgentState`, `apply_event`, `load_state` | `KnownDefectContracts.test_conflicting_repeated_event_id_fails`, `P0RegressionTests.test_conflicting_event_replay_after_save_load` | Two modes only; no episode count or migration tool. |
| TMP-006 | Partially implemented | `core.records.TimeInterval`, `CanonicalEvent`, `reconcile_events` | `CanonicalRecordTests.test_event_identity_conflict_supersession_and_round_trip` | Scanner dictionary adapter and method-family normalization absent. |
| EVD-003 | Partially implemented | `evidence.records.EvidenceRecord`, `reconcile_evidence`, `to_observation` | `CanonicalRecordTests.test_evidence_contract_and_explicit_independence` | Heterogeneous adapters and generated-ID policy absent. |
| REL-004 | Partially implemented | `relations.directed.DirectedGraph.reachable`, `.cycles`, `.dependency_order` | `DirectedGraphTests.test_direction_topology_serialization_and_undirected_separation`, `.test_cycles_disconnected_conflicts_and_missing_nodes` | Functional assignment rules and dedicated chain/root/reciprocal output absent. |
| REL-006 | Specified; prerequisite only | `relations.graph.relation_matches`, `relations.directed.DirectedGraph` | Graph tests establish storage/traversal prerequisites only | Position and relative-motion feature extraction absent. |
| EVD-009 | Partially implemented | `evidence.graph_links.shared_origin_components` | `DirectedGraphTests.test_shared_origin_does_not_claim_independence` | No coherence, method-diversity or claim-level graph deduplication. |
| REL-003 | Partially implemented | `rules.table.RuleTable.evaluate` | `RuleTests.test_conflict_priority_tie_and_bounds` | No population normalization basis. |
| REL-008 | Partially implemented | `rules.table.Predicate`, `Rule`, `RuleTable.evaluate` | `RuleTests.test_context_activation_unknown_and_trace`, `.test_eligibility_and_applicability_are_distinct` | Application ontology predicates remain caller-owned. |

These classifications are intentionally narrower than a package's general capability. A directed graph does not implement relative-motion feature extraction; a shared-origin cluster does not deduplicate weighted claim support.

## Behavioral differences

- Zero magnitude, relevance, or confidence observations remain in the selection trace but no longer count as support, opposition, or independent confirmation. Claim decisions now explicitly reject absent positive strength.
- Methodology parameters are deep snapshots. Unsupported, cyclic and nonfinite parameter values now fail construction. Fingerprints identify methodology configuration separately from package version.
- Agent replay distinguishes identical payloads from conflicting payloads. Stored event fingerprints extend the JSON schema. Existing files with prior event IDs but no fingerprints raise `StateMigrationError` instead of being silently accepted.
- Directed graph, canonical records and rules are additive APIs. Existing undirected graph, temporal, criteria, composition and demo behavior is preserved on the seven synthetic fixtures. Agent demo output gains event fingerprints; all other fields match the prior fixture.
- Evidence now declares a dependency on Relations for optional graph-link analysis. Rules is a separate tenth package depending only on Core.

## Verification and deferred work

`FOUNDATION_VERIFICATION.json` contains test, build, install, demo, dependency and artifact-hash results. `PUBLIC_CONTRACTS.md` defines public inputs, outputs, semantics, failures and complexity. The next engineering sequence should implement explicit heterogeneous adapters and stable-ID policy, then typed pairwise feature extraction, then graph-backed evidence deduplication/coherence, then fuller rule score normalization and application adapters. This directive does not add application ontologies, AI orchestration, or empirical validation.
