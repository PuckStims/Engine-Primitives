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
- Inputs: Nonempty methodology name and version, finite JSON-like parameter mapping.
- Outputs: Recursively immutable MethodologyProfile, canonical dictionary, stable SHA-256 configuration fingerprint.
- Operation: Recursively snapshot and validate parameters; hash sorted canonical UTF-8 JSON of name, version, and values.
- Parameters: Name, methodology version, nested parameters. Package release version is separate.
- Invariants: Caller mutations cannot change the profile or fingerprint; key order cannot change the fingerprint.
- Edge cases and failure: Unsupported objects, empty keys, and nonfinite values raise ValidationError. Version strings are caller governed.
- Complexity: O(N log K) construction and fingerprinting for N nested values and K mapping keys; no caching.
- Validation: tests/test_foundations_007.py::P0RegressionTests.test_nested_profile_snapshot_fingerprint_and_schema.
- Maturity: Implemented
- Repository fidelity: complete implementation of this neutral profile contract
- Unresolved fields: none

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
