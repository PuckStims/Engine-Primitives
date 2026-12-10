# Evidence computational contracts

Related executable code is recorded separately from implementation of the target contract.

## EVD-001 — Policy registry with output eligibility

- Purpose: Policy registry with output eligibility
- Inputs: Method IDs, output IDs, and policy registry.
- Outputs: Eligibility metadata or explicit denial.
- Operation: Resolve declarative method and output rules.
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## EVD-002 — Decomposed score accounting

- Purpose: Decomposed score accounting
- Inputs: Event profile and component score records.
- Outputs: Component breakdown and rank reasons.
- Operation: Combine bounded additive components while retaining contributions.
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## EVD-003 — Typed evidence intermediate representation

- Purpose: Typed evidence intermediate representation
- Inputs: Explicit stable ID, claim ID, interval, provenance, value state, polarity, and separate optional magnitude, relevance, confidence.
- Outputs: EvidenceRecord with deterministic JSON, full-record fingerprint and ID-independent content identity; reconciled stable-ID-sorted set; explicit adapter to Observation requiring a caller-supplied independence group.
- Operation: Typed validation, canonical serialization, identical replay collapse, conflicting-ID rejection and declared supersession check.
- Parameters: No inferred independence or statistical calibration; caller provides source relationships and independence group.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Missing/unavailable measures must be absent; zero is distinct from missing; unknown group prevents conversion to Observation; duplicate IDs with differing content fail.
- Complexity: O(N log N) reconciliation sort plus payload hashing.
- Validation: tests/test_foundations_007.py::CanonicalRecordTests.test_evidence_contract_and_explicit_independence.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation; heterogeneous normalization and generated IDs remain adapter work
- Unresolved fields: heterogeneous source adapters and identity assignment policy

## EVD-004 — Typed conflict detector

- Purpose: Typed conflict detector
- Inputs: Evidence intervals, operation labels, and conflict scores.
- Outputs: Contradiction records with supporting evidence IDs.
- Operation: Apply overlap and compatibility predicates with threshold.
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## EVD-005 — Event-set structural convergence

- Purpose: Event-set structural convergence
- Inputs: Current event timeline blocks and confidence
- Outputs: Convergence objects and prose selections
- Operation: Time/domain overlap and anchor qualification
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## EVD-006 — Multi-source topic score and confidence

- Purpose: Multi-source topic score and confidence
- Inputs: Directed relations overlays and composite
- Outputs: Topic signatures polarity and convergence
- Operation: Family confidence and bounded salience
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## EVD-007 — Feature extraction into typed counts and relations

- Purpose: Feature extraction into typed counts and relations
- Inputs: baseline payload
- Outputs: Normalized features
- Operation: Count and relation normalization
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## EVD-008 — Decomposed confidence score

- Purpose: Decomposed confidence score
- Inputs: Signal exactness, state quality, and calculation-integrity components.
- Outputs: Decomposed confidence and eligibility.
- Operation: Weight named components with uncertainty modifiers.
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## EVD-009 — Graph-based evidence deduplication

- Purpose: Graph-based evidence deduplication
- Inputs: DirectedGraph with explicit duplicate_of/shared_origin edges and evidence node IDs.
- Outputs: Deterministic shared-origin components; graph retains direction, type and provenance.
- Operation: Weak-connect only explicit shared-origin/duplicate edges over supplied evidence IDs.
- Parameters: Edge type filter is fixed to two declared provenance relationships.
- Invariants: Required edge direction and type survive transformation.; Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Missing evidence nodes and duplicate supplied IDs raise ValidationError. Correlation edges do not imply shared origin. Coherence scores, diverse-method counts and deduplicated support are not implemented.
- Complexity: O(V+E) on supplied evidence nodes and graph edges, excluding graph construction.
- Validation: tests/test_foundations_007.py::DirectedGraphTests.test_shared_origin_does_not_claim_independence.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation limited to explicit shared-origin clustering
- Unresolved fields: coherence scoring and evidence synthesis integration

## EVD-010 — Layered expert-system extension

- Purpose: Layered expert-system extension
- Inputs: Base EIA features and scores
- Outputs: Additional layers
- Operation: Rule-based layer assembly
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## EVD-011 — Unimplemented uncertainty estimation design

- Purpose: Unimplemented uncertainty estimation design
- Inputs: Proposed relation uncertainty samples
- Outputs: No verified interval robustness output
- Operation: Documented plan and limitation
- Parameters: Unresolved.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define selection trace, missing-leaf, and fallback-exhaustion tests.
- Maturity: Conceptual
- Repository fidelity: conceptual proposal
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## EVD-012 — Inferred reusable fusion seam

- Purpose: Inferred reusable fusion seam
- Inputs: Separate clock family arrays
- Outputs: No unified all_events contract for every family
- Operation: Observed consumer concatenation and typed synthesis
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Conceptual
- Repository fidelity: conceptual proposal
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## EVD-013 — Inferred provenance recovery operation

- Purpose: Inferred provenance recovery operation
- Inputs: Signal intervals and daily series.
- Outputs: Contributor IDs for each day.
- Operation: Join signal intervals to dates without losing IDs.
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## EVD-014 — Multi-family evidence extraction and scoring

- Purpose: Multi-family evidence extraction and scoring
- Inputs: baseline payload and input-time state
- Outputs: Evidence records scores and audit metadata
- Operation: Family weighted scores and confidence modifiers
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## EVD-015 — Multi-feature convergence scoring

- Purpose: Multi-feature convergence scoring
- Inputs: Peak diagnostics, typed relation edges, assignment rules, and state records.
- Outputs: Contextual factors with provenance; category ontology unresolved.
- Operation: Bounded weighted feature overlap
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: output_contract, configurable_parameters, edge_cases_and_failures, complexity

## EVD-016 — Explicit capability registry

- Purpose: Explicit capability registry
- Inputs: Method definitions, versions, and activation flags.
- Outputs: Selectable method metadata and inactive reasons.
- Operation: Insert and resolve registry entries by version/status.
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity
