# Foundations computational contracts

Related executable code is recorded separately from implementation of the target contract.

## FND-001 — Typed normalization and validation boundary

- Purpose: Typed normalization and validation boundary
- Inputs: Date, time, location, and optional route fields.
- Outputs: Normalized intake fields or validation error.
- Operation: Parse dates and bounded fields.
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## FND-002 — Disambiguate local time into UTC instants

- Purpose: Disambiguate local time into UTC instants
- Inputs: Local date/time, timezone, and offset preference.
- Outputs: UTC instant or explicit ambiguous/nonexistent-time result.
- Operation: Detect folds and gaps and match offsets.
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## FND-003 — External numerical library adapter with per-item failure metadata

- Purpose: External numerical library adapter with per-item failure metadata
- Inputs: Julian day entity identifier and numerical source assets
- Outputs: Position and calculation trace
- Operation: Numerical lookup with failure isolation
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## FND-004 — Canonical feature snapshot

- Purpose: Canonical feature snapshot
- Inputs: Typed entity records and provider outputs.
- Outputs: Canonical feature snapshot with missingness and provenance.
- Operation: Normalize fields and assemble a deterministic schema.
- Parameters: Schema, entity IDs, provider precedence.
- Invariants: Unresolved.
- Edge cases and failure: Absent provider outputs and conflicting IDs.
- Complexity: Not established.
- Validation: Schema and missing-field fixtures.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: semantic_invariants, complexity

## FND-005 — Versioned calculation policy profile

- Purpose: Versioned calculation policy profile
- Inputs: Methodology name, version, and mapping.
- Outputs: MethodologyProfile with string and Mapping-type checks.
- Operation: Validate nonempty strings and mapping type; do not traverse parameters.
- Parameters: Name, version, mapping.
- Invariants: Unresolved.
- Edge cases and failure: Parameter contents remain mutable and unvalidated.
- Complexity: O(1) for current checks.
- Validation: Current synthetic package tests; no whole-system or empirical equivalence claim.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation
- Unresolved fields: semantic_invariants

## FND-006 — Parallel numerical payload implementation

- Purpose: Parallel numerical payload implementation
- Inputs: baseline data and numerical source
- Outputs: Backend payload and saved state data
- Operation: numerical source lookup and relation geometry
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity
