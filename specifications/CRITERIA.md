# Criteria computational contracts

Related executable code is recorded separately from implementation of the target contract.

## CRT-001 — Input-quality propagated eligibility

- Purpose: Input-quality propagated eligibility
- Inputs: input time state and relevant feature dependence
- Outputs: Confidence assessment and availability flags
- Operation: Explicit state validation and dependency gates
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CRT-002 — Multi-dimensional score vector

- Purpose: Multi-dimensional score vector
- Inputs: Typed features and scoring policy.
- Outputs: Bounded component scores and driver metadata.
- Operation: Weighted bounded combinations and dominant-component selection.
- Parameters: Feature schema, weights, bounds, tie policy.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Missing features and invalid weights.
- Complexity: Not established.
- Validation: Boundary, monotonicity, and tie tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## CRT-003 — Context-sensitive event relevance profile

- Purpose: Context-sensitive event relevance profile
- Inputs: baseline features and input-time state
- Outputs: Target weights focal points and confidence
- Operation: Weighted feature projection and confidence modifiers
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.; Event identity, order, and interval boundaries remain explicit.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CRT-004 — Budgeted ranking with diversity controls

- Purpose: Budgeted ranking with diversity controls
- Inputs: Scored events and output limits
- Outputs: Selected dated events
- Operation: Score sorting caps and event identity deduplication
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CRT-005 — Multi-axis expert-system ranking

- Purpose: Multi-axis expert-system ranking
- Inputs: Extracted state features and overlay state
- Outputs: Mode scores and contributions
- Operation: Weighted feature scoring polarity and balance
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CRT-006 — Stateful score fusion

- Purpose: Stateful score fusion
- Inputs: Baseline scores and client check-in
- Outputs: State snapshot primary and secondary mode
- Operation: Overlay normalization and argmax
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CRT-007 — Decision provenance with explicit rejection reasons

- Purpose: Decision provenance with explicit rejection reasons
- Inputs: ClaimEvidence, claim ID, and ClaimPolicy.
- Outputs: Eligibility state, reasons, IDs; no attempt ledger.
- Operation: Require positive support intensity, then evaluate group count, confidence, and opposition thresholds.
- Parameters: Minimum groups, confidence floor, opposition ceiling, missing behavior.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Zero-strength or zero-relevance records remain traceable but cannot supply affirmative support; missing evidence is explicit. No persistent attempt ledger.
- Complexity: O(G) plus copied IDs.
- Validation: tests/test_adversarial_assumptions.py::KnownDefectContracts.test_zero_strength_support_is_ineligible and tests/test_foundations_007.py::P0RegressionTests.test_zero_relevance_mixed_opposition_and_missing.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation
- Unresolved fields: none

## CRT-008 — Versioned feature eligibility registry

- Purpose: Versioned feature eligibility registry
- Inputs: Feature definitions, versions, flags, and context.
- Outputs: Eligible features with reasons.
- Operation: Resolve versioned definitions and activation conditions.
- Parameters: Version precedence, flags, unknown-key policy.
- Invariants: Unresolved.
- Edge cases and failure: Unknown versions must not inherit unrelated rules.
- Complexity: Not established.
- Validation: Version and unknown-key tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: semantic_invariants, complexity

## CRT-009 — Weighted node salience

- Purpose: Weighted node salience
- Inputs: baseline placements relations and angles
- Outputs: Per-entity prominence tiers
- Operation: Feature-weighted centrality heuristic
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CRT-010 — Feature query and score utility library

- Purpose: Feature query and score utility library
- Inputs: Typed payload and feature-query parameters.
- Outputs: Selected feature or computed score with trace.
- Operation: Evaluate query predicates, distances, counts, and thresholds.
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: related independent implementation
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CRT-011 — Two-pass ranked selection under per-entity, per-family, and per-type diversity caps

- Purpose: Two-pass ranked selection under per-entity, per-family, and per-type diversity caps; second pass fills remaining slots.
- Inputs: Ranked candidates with entity, family, and type labels.
- Outputs: Ordered diverse subset and rejection trace.
- Operation: Two-pass capped selection; second pass relaxes named caps.
- Parameters: Limit and per-label caps.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Tie order, exhausted pool, and cap relaxation.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity
