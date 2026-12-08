# Validation computational contracts

Related executable code is recorded separately from implementation of the target contract.

## VAL-001 — Multi-format renderer and consistency checker

- Purpose: Multi-format renderer and consistency checker
- Inputs: Typed document tree, rendering target, and presentation policy.
- Outputs: DOCX and parity issues
- Operation: Node dispatch style mapping marker comparison
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## VAL-002 — Reproducible artifact provenance

- Purpose: Reproducible artifact provenance
- Inputs: Input files, method versions, and artifact paths.
- Outputs: Manifest with versions and fingerprints.
- Operation: Hash artifacts and bind method versions.
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define duplicate, opposing, missing, and provenance-preservation tests.
- Maturity: Specified
- Repository fidelity: related independent implementation
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## VAL-003 — Outcome ledger baseline and ablation framework

- Purpose: Outcome ledger baseline and ablation framework
- Inputs: Prediction sidecar outcomes and seed
- Outputs: Baseline comparisons and ablation report
- Operation: Matched random windows seeded reproducibility
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.; Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## VAL-004 — Regression artifact packaging

- Purpose: Regression artifact packaging
- Inputs: Fixture inputs and report contexts
- Outputs: Review pack and fixture data
- Operation: Deterministic fixture assembly
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## VAL-005 — Regression differential harness

- Purpose: Regression differential harness
- Inputs: Two report output sets
- Outputs: Difference summary
- Operation: Structured output comparison
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## VAL-006 — Release readiness packaging

- Purpose: Release readiness packaging
- Inputs: Fixture suite and output directory
- Outputs: Baseline manifest and review pack
- Operation: Test result aggregation and artifact fingerprints
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## VAL-007 — Canonical data model with validation

- Purpose: Canonical data model with validation
- Inputs: Raw angle labels and formula outputs
- Outputs: Canonical typed records
- Operation: Alias normalization and dataclass serialization
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## VAL-008 — Recursive inspection of nested output records against a prohibited vocabulary, coupled to schema and score checks

- Purpose: Recursive inspection of nested output records against a prohibited vocabulary, coupled to schema and score checks.
- Inputs: Nested output records, vocabulary policy, schema.
- Outputs: Violation paths and pass/fail decision.
- Operation: Recursively inspect structured records.
- Parameters: Vocabulary and schema policy.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Nested lists and missing fields remain visible.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## VAL-009 — Extract selected window fields from generated HTML into a structured review ledger with blank human-coded outcome fields

- Purpose: Extract selected window fields from generated HTML into a structured review ledger with blank human-coded outcome fields.
- Inputs: Generated HTML and extraction policy.
- Outputs: Structured review ledger with blank human-coded outcomes.
- Operation: Extract selected fields into stable rows.
- Parameters: Selectors and row identity.
- Invariants: Required edge direction and type survive transformation.; Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Missing markers and malformed HTML.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity
