# Spatial computational contracts

Related executable code is recorded separately from implementation of the target contract.

## SPA-001 — Fuzzy geographic entity resolution with ambiguity control

- Purpose: Fuzzy geographic entity resolution with ambiguity control
- Inputs: Place text and local gazetteer
- Outputs: Coordinates timezone or explicit ambiguity
- Operation: Name normalization candidate sorting and country region matching
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## SPA-002 — Spatial reference-frame transformation

- Purpose: Spatial reference-frame transformation
- Inputs: baseline state destination coordinates
- Outputs: Relocated placements and change record
- Operation: Recompute angular frame and categorical reassignment
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define frame, unit, wrap, and degenerate-geometry tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## SPA-003 — Feature extraction and evidence ranking

- Purpose: Feature extraction and evidence ranking
- Inputs: Candidates with metrics and weighted criteria.
- Outputs: Pool-relative ranked candidates; feature extraction absent.
- Operation: Midrank percentiles and weighted mean.
- Parameters: Weights, direction, missing policy.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Missing metrics fail or drop row; one-item pool maps to 0.5.
- Complexity: O(C N^2) for C criteria and N candidates.
- Validation: Current synthetic package tests; no whole-system or empirical equivalence claim.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation
- Unresolved fields: none

## SPA-004 — Spherical nearest-point search

- Purpose: Spherical nearest-point search
- Inputs: baseline geometry and destination coordinates
- Outputs: Line items distances and strength bands
- Operation: Sidereal transforms and haversine distance
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## SPA-005 — Bearing cross-track and along-track geometry

- Purpose: Bearing cross-track and along-track geometry
- Inputs: Origin, destination, waypoints, and reference bearing in a declared coordinate frame.
- Outputs: Ranked directions and route evidence
- Operation: Spherical trigonometry and weighted alignment
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## SPA-006 — Spatiotemporal window scanner

- Purpose: Spatiotemporal window scanner
- Inputs: baseline and destination plus date range
- Outputs: TimingWindow records and evidence
- Operation: Time sampling angular targets and threshold windows
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## SPA-007 — Intent-to-weight profile mapping

- Purpose: Intent-to-weight profile mapping
- Inputs: Intent descriptors and candidate context.
- Outputs: Contextual weight profile.
- Operation: Map declared intent categories to bounded weights.
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## SPA-008 — Typed semantic intermediate representation

- Purpose: Typed semantic intermediate representation
- Inputs: Location evidence and taxonomy
- Outputs: Resolved meaning evidence
- Operation: Mapping confidence and source references
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define duplicate, opposing, missing, and provenance-preservation tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## SPA-009 — Evidence clusterer with confidence bands

- Purpose: Evidence clusterer with confidence bands
- Inputs: Resolved evidence records
- Outputs: Theme clusters and bands
- Operation: Strength aggregation and categorical grouping
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define duplicate, opposing, missing, and provenance-preservation tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## SPA-010 — Hierarchical content planning

- Purpose: Hierarchical content planning
- Inputs: Goal profile and evidence clusters
- Outputs: Ordered report plan
- Operation: Rule-based relevance and section routing
- Parameters: Unresolved.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define selection trace, missing-leaf, and fallback-exhaustion tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## SPA-011 — Multi-entity feature differencing

- Purpose: Multi-entity feature differencing
- Inputs: Two place evidence records
- Outputs: Comparative feature and tradeoff record
- Operation: Matched dimensions and relative scoring
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## SPA-012 — Candidate schema and eligibility gate

- Purpose: Candidate schema and eligibility gate
- Inputs: Candidate JSON catalog
- Outputs: Validated active destinations
- Operation: Schema rules and active flags
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## SPA-013 — ETL with stable entity IDs

- Purpose: ETL with stable entity IDs
- Inputs: GeoNames rows or cache
- Outputs: Normalized city candidates
- Operation: Slug IDs population tiers deduplication
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## SPA-014 — Local indexed candidate store

- Purpose: Local indexed candidate store
- Inputs: Normalized city records and filters
- Outputs: Candidate query results
- Operation: SQLite upsert and curated overlay merge
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## SPA-015 — Multi-factor candidate ranking with optional similarity policy

- Purpose: Multi-factor candidate ranking with optional similarity policy
- Inputs: Candidates with metrics and weighted criteria.
- Outputs: Pool-relative rankings; similarity filtering absent.
- Operation: Midrank percentiles and weighted mean.
- Parameters: Weights, direction, missing policy.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Near duplicates are not removed; pool changes scores.
- Complexity: O(C N^2).
- Validation: Current synthetic package tests; no whole-system or empirical equivalence claim.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation
- Unresolved fields: none
