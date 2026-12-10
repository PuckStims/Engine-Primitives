# State computational contracts

Related executable code is recorded separately from implementation of the target contract.

## STA-001 — Atomic file persistence and temporal window policy

- Purpose: Atomic file persistence and temporal window policy
- Inputs: Text output path report type and start date
- Outputs: Atomic output and bounded report interval
- Operation: Temporary-file replace and calendar alignment
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## STA-002 — Local ephemeral state store

- Purpose: Local ephemeral state store
- Inputs: Session key, JSON payload, storage root, and expiry policy.
- Outputs: Scoped state file or cleanup result.
- Operation: Scope paths, persist records, expire by policy.
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: related independent implementation
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## STA-003 — Service facade and workflow state

- Purpose: Service facade and workflow state
- Inputs: Web request and report definition
- Outputs: ReportResult or input error
- Operation: Validation dispatch and artifact routing
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## STA-004 — Finite-state lifecycle with memory

- Purpose: Finite-state lifecycle with memory
- Inputs: AgentState, unique AgentEvent, hysteresis thresholds.
- Outputs: Updated two-mode state, IDs, provenance and event content fingerprints; no episode count.
- Operation: Clamp additive delta, apply REST/ACTIVE hysteresis.
- Parameters: Entry/exit thresholds and event delta.
- Invariants: Wrap-equivalent inputs have equivalent results.
- Edge cases and failure: Identical replay returns the state unchanged; conflicting content under a known ID raises EventConflictError. Legacy persisted states with prior events but no fingerprints raise StateMigrationError.
- Complexity: O(E) for E prior event IDs.
- Validation: tests/test_adversarial_assumptions.py::KnownDefectContracts.test_conflicting_repeated_event_id_fails and tests/test_foundations_007.py::P0RegressionTests.test_conflicting_event_replay_after_save_load.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation
- Unresolved fields: none

## STA-005 — Machine-readable provenance package

- Purpose: Machine-readable provenance package
- Inputs: Signals windows candidates and baseline snapshot
- Outputs: Sidecar with event linkage and daily contributors
- Operation: Stable IDs structured schema and explicit provenance
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define duplicate, opposing, missing, and provenance-preservation tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## STA-006 — API facade over local calculation engine

- Purpose: API facade over local calculation engine
- Inputs: Profile and request
- Outputs: API state timeline and job output
- Operation: Input normalization engine import bridge and provenance
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define duplicate, opposing, missing, and provenance-preservation tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity
