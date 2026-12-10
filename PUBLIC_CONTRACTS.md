# Public contracts

Python 3.11+, standard-library runtime. The source repository and research catalog are not runtime inputs. All new records are immutable dataclasses or immutable snapshots. Invalid records raise `ValidationError` subclasses; algorithmically unsupported target behavior remains explicitly deferred in the registry.

## Identity, time and values

`MethodologyProfile(name, version, parameters)` recursively snapshots finite JSON-like parameters. `identity` is `name@version`; `fingerprint` is SHA-256 of canonical JSON over the entire profile. Package release version is separate. Mapping key order does not affect the fingerprint. Cycles, unsupported objects and nonfinite numbers fail.

`ValueState` distinguishes `present`, `neutral`, `missing`, `unavailable`. `RecordValue(PRESENT, 0)` is valid and distinct from `RecordValue(MISSING)`. Non-present states carry no value. `TimeInterval(start, end)` converts aware timestamps to UTC and uses **closed** boundaries `[start, end]`; a zero-length interval denotes one instant. `contains` and `overlaps` include endpoints. Naive or reversed timestamps fail.

`CanonicalEvent` requires a stable caller-supplied `record_id`, `TimeInterval`, matching `Provenance.record_id`, `RecordValue`, and optional declared parent/upstream/supersession IDs. `fingerprint` hashes the full record; `content_identity` hashes content and source metadata while excluding the record ID. `to_dict`, `to_json`, and `from_dict` provide deterministic round trips. `reconcile_events` collapses identical replay; a reused ID with different content raises `RecordConflictError`. A `supersedes_id` must resolve within the supplied batch and cannot form a cycle. Superseded records remain in the returned set for traceability.

`EvidenceRecord` adds `claim_id`, `Polarity`, and separate optional `magnitude`, `relevance`, `confidence` in `[0,1]`. Missing or unavailable values cannot carry numeric measures. Confidence is not treated as calibrated probability. `reconcile_evidence` uses the same replay and supersession policy. `to_observation(record, independence_group)` requires an explicit caller-established group; distinct IDs or source IDs never imply independence.

## Claim support and agent replay

`synthesize` retains zero-value selected IDs for traceability but counts a selected observation toward support or opposition only when `intensity * relevance * confidence > 0`. `evaluate_claim` requires positive `support_intensity` and records `no_positive_support` on rejection. Missing evidence follows the caller's `ClaimPolicy.missing_behavior`. Support and opposition are retained separately.

`AgentEvent.fingerprint` hashes ID, finite delta and provenance. `apply_event` returns an identical state for identical ID and payload; a conflicting payload under an existing ID raises `EventConflictError`. `save_state` persists fingerprints. `load_state` rejects legacy states with prior events but no fingerprints using `StateMigrationError` because replay safety cannot be reconstructed from IDs alone.

## Directed graph

`DirectedGraph(nodes, edges, duplicate_policy="reject", missing_node_policy="reject")` uses stable node/edge IDs, opaque edge types, and mandatory edge provenance. `collapse_identical` permits identical repeated IDs; a conflicting repeated ID always fails. Distinct edge IDs are retained as separate multigraph edges even when endpoints and type match; this does not assert independent observations. `placeholder` creates visibly marked nodes for missing endpoints. `incoming`, `outgoing`, `reachable`, `cycles`, and `dependency_order` accept optional edge-type filters. `dependency_order` treats source → target as prerequisite → dependent and rejects cycles. Graph JSON round trips preserve direction, edge type and provenance. Directed graph operations do not infer causation from correlation labels. Existing undirected `connected_components` remains separate.

`shared_origin_components(graph, evidence_ids)` weak-connects only explicitly typed `shared_origin` and `duplicate_of` edges. It does not infer independent sources, calculate coherence, or deduplicate claim support.

## Declarative rules

`Predicate(scope, field, operator, operand)` supports `eq`, `ne`, numeric `lt/le/gt/ge`, `in`, and `exists`; `scope` is `feature` or `context`. No dynamic expression evaluation occurs. Missing or null fields yield unknown except for `exists`. Ordered comparisons require finite numeric values.

`Rule` carries ID, label, integer priority, finite weight, eligibility predicates, context guards, applicability predicates, feature conditions and enabled state. Evaluation checks these stages in that order. False eligibility withholds a rule; false context, applicability or conditions unmatch it. Unknown values follow the declared unknown policy at the stage where they arise. `RuleTable` carries a name, methodology version, score bounds, unknown policy (`withhold`, `reject`, `unmatched`), conflict policy (`error`, `priority`, `tie_order`) and optional complete tie order. `evaluate` sorts rules by descending priority then ID, produces matched/unmatched/withheld trace with per-rule contributions, sums raw scores by label, clamps scores to declared bounds, and resolves top-score ties by policy. Missing context never silently activates a rule. A table fingerprint covers all rule data and policies. Priority/tie policies are deterministic; unresolved ambiguity raises `RuleConflictError`.

## Complexity and limits

Profile/record hashing is linear in serialized data apart from mapping-key sorting. Event/evidence reconciliation sorts IDs in `O(N log N)` and hashes each payload. Graph reachability is `O(V+E)`; topological ordering is `O((V+E) log V)`; simple cycle enumeration may be exponential. Rule evaluation is `O(RP + R log R)` for `R` rules and up to `P` predicates each. These are algorithmic bounds, not performance benchmarks. Specialized scanner adapters, pairwise motion feature extraction, coherence scores, persistent claim-attempt ledgers and application-specific rule ontologies remain unimplemented.
