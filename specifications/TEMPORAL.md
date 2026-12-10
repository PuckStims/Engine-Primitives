# Temporal computational contracts

Related executable code is recorded separately from implementation of the target contract.

## TMP-001 — Coarse-to-fine periodic event detection

- Purpose: Coarse-to-fine periodic event detection
- Inputs: baseline targets date interval step and activation profile
- Outputs: Entry peak leave and multi-pass cycle events
- Operation: Sampled crossing search refinement and cycle merge
- Parameters: Unresolved.
- Invariants: Wrap-equivalent inputs have equivalent results.; Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define periodicity, wrap, zero-period, and phase-boundary tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-002 — Numerical root and local optimum search

- Purpose: Numerical root and local optimum search
- Inputs: Sampled angle differences and time bracket
- Outputs: Contact instants and boundaries
- Operation: Bisection and golden-section minimization
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## TMP-003 — Heterogeneous event detector interface

- Purpose: Heterogeneous event detector interface
- Inputs: Time-indexed measurements and detector definitions.
- Outputs: Typed events with detector identity and provenance.
- Operation: Compose detector-specific crossing and derivative operations.
- Parameters: Detector registry, thresholds, sampling step.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Gaps, simultaneous events, and detector failures.
- Complexity: Not established.
- Validation: Per-detector boundary and isolation tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## TMP-004 — High-resolution event sampling and priority selection

- Purpose: High-resolution event sampling and priority selection
- Inputs: Time interval, feature snapshot, and detector policy.
- Outputs: Dated sampled activations with priority metadata.
- Operation: Sample events, apply tolerance filters, reject boundary artifacts.
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Specified
- Repository fidelity: related independent implementation
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-005 — Policy-driven alternate event scanner

- Purpose: Policy-driven alternate event scanner
- Inputs: baseline payload interval and formula config
- Outputs: Alternate event windows; independent schema unresolved.
- Operation: Target eligibility and contact scanning
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: output_contract, configurable_parameters, edge_cases_and_failures, complexity

## TMP-006 — Canonical event envelope and provenance adapter

- Purpose: Canonical event envelope and provenance adapter
- Inputs: Explicit record ID, closed UTC interval, Provenance, RecordValue, optional parent/upstream/supersedes IDs.
- Outputs: CanonicalEvent, deterministic JSON, full-record fingerprint and ID-independent content identity; reconciliation returns stable-ID-sorted records.
- Operation: Validate typed fields, normalize timestamps to UTC, recursively snapshot payload, hash canonical serialization; collapse identical replay, reject conflicting IDs.
- Parameters: No implicit scanner adapter; caller supplies identity and source relationships.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Naive timestamps, reversed intervals, self-reference, unresolved or cyclic supersession and conflicting IDs raise typed validation errors. Instant intervals are valid. Scanner-specific confidence trace is not implemented.
- Complexity: O(N log N) reconciliation sort for N records, plus content hashing over payload size.
- Validation: tests/test_foundations_007.py::CanonicalRecordTests.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation; typed envelope exists, scanner adapter does not
- Unresolved fields: scanner adapter and method-family normalization

## TMP-007 — Temporal and thematic event correlation

- Purpose: Temporal and thematic event correlation
- Inputs: Adapter-supplied cyclic schedule events, time-scaled trajectories, and shared-offset events.
- Outputs: Enriched family arrays and link references
- Operation: Overlap topic and score routing
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-008 — Periodic return crossing search

- Purpose: Periodic return crossing search
- Inputs: baseline longitudes and date interval
- Outputs: Return events with exact moments
- Operation: Signed angular difference crossing and bisection
- Parameters: Unresolved.
- Invariants: Wrap-equivalent inputs have equivalent results.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define periodicity, wrap, zero-period, and phase-boundary tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-009 — Deterministic cyclic scheduler

- Purpose: Deterministic cyclic scheduler
- Inputs: Epoch, positive cycle length, phase policy, and interval.
- Outputs: Ordered segments with exact boundaries.
- Operation: Map time to phase and emit ordered segments.
- Parameters: Period, phase, segment order, closure.
- Invariants: Unresolved.
- Edge cases and failure: Zero period and adjacent-boundary overlap.
- Complexity: Not established.
- Validation: Periodicity and partition properties.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: semantic_invariants, complexity

## TMP-010 — Hierarchical cyclic interval generator

- Purpose: Hierarchical cyclic interval generator
- Inputs: Parent intervals and subdivision rules.
- Outputs: Nested child intervals with parent links.
- Operation: Recursively partition intervals by configured ratios.
- Parameters: Depth, ratios, rounding, closure.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Children must not overlap or leave gaps without policy.
- Complexity: Not established.
- Validation: Partition conservation and rounding tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## TMP-011 — Time-scaled trajectory detector

- Purpose: Time-scaled trajectory detector
- Inputs: Trajectory, time transform, predicate, and interval.
- Outputs: Crossing or optimum events with source and transformed time.
- Operation: Reparameterize time and detect target events.
- Parameters: Scale, interpolation, tolerance, sampling.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Non-monotonic transforms and sparse samples.
- Complexity: Not established.
- Validation: Identity-transform and crossing tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## TMP-012 — Shared-offset periodic projection

- Purpose: Shared-offset periodic projection
- Inputs: Periodic positions and shared offset function.
- Outputs: Projected positions and optional predicate hits.
- Operation: Add a common offset modulo a positive period.
- Parameters: Period, offset, sampling, wrap convention.
- Invariants: Wrap-equivalent inputs have equivalent results.
- Edge cases and failure: Wrap equivalence and invalid period.
- Complexity: Not established.
- Validation: Translation and wrap properties.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## TMP-013 — Interval graph clustering

- Purpose: Interval graph clustering
- Inputs: Evidence intervals with method and topic labels.
- Outputs: Interval clusters with member IDs and provenance.
- Operation: Build overlap links and cluster under compatibility rules.
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.; Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: related independent implementation
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-014 — Multiscale temporal synthesis

- Purpose: Multiscale temporal synthesis
- Inputs: Evidence interval months and domain map
- Outputs: Temporal clusters, conflicts, coarse interval summaries, and explanatory categories; schema unresolved.
- Operation: Interval aggregation and topic recurrence
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: output_contract, configurable_parameters, edge_cases_and_failures, complexity

## TMP-015 — Sequence smoothing and continuity tracking

- Purpose: Sequence smoothing and continuity tracking
- Inputs: Events convergences months and content pack
- Outputs: Month climate and continuity records
- Operation: Weighted event selection and adjacent-period links
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-016 — Typed multi-clock signal adapter

- Purpose: Typed multi-clock signal adapter
- Inputs: Events from several declared clocks, baseline, and scores.
- Outputs: Signals with method family, strength, role, and IDs.
- Operation: Normalize weights and group stable signal identities.
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-017 — Centered baseline and residual decomposition

- Purpose: Centered baseline and residual decomposition
- Inputs: Dated role-tagged signals, range, odd window widths.
- Outputs: Daily raw, structural, trigger, smooth, baseline, residual, contributors.
- Operation: Sum active signals; centered truncated means; smooth minus baseline.
- Parameters: Smooth width, baseline width, roles.
- Invariants: Unresolved.
- Edge cases and failure: Duplicate IDs and invalid widths fail; edge windows truncate.
- Complexity: O(D S log S + D W) upper bound.
- Validation: Current synthetic package tests; no whole-system or empirical equivalence claim.
- Maturity: Implemented
- Repository fidelity: complete implementation
- Unresolved fields: semantic_invariants

## TMP-018 — Peak detection with prominence and separation

- Purpose: Peak detection with prominence and separation
- Inputs: Contiguous residual series and contributor signals.
- Outputs: Peak windows with prominence and boundary diagnostics.
- Operation: Detect maxima, prominence, minimum separation, zero crossings.
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: related independent implementation
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## TMP-019 — Temporal context adapter

- Purpose: Temporal context adapter
- Inputs: Date, adapter-defined category, and event records.
- Outputs: Daily and weekly periodic context
- Operation: Time-window aggregation
- Parameters: Unresolved.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-020 — Unimplemented time-transform specification

- Purpose: Unimplemented time-transform specification
- Inputs: Proposed baseline and time parameters
- Outputs: No current scanner output
- Operation: Documented method charter only
- Parameters: Unresolved.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define interval-closure, ordering, overlap, and continuity tests.
- Maturity: Conceptual
- Repository fidelity: conceptual proposal
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-021 — Time-bin summary utilities

- Purpose: Time-bin summary utilities
- Inputs: Event and state structures
- Outputs: Monthly activated domains and annual arc
- Operation: Weighted bins and tier labels
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-022 — Shared-calendar feature transformation

- Purpose: Shared-calendar feature transformation
- Inputs: Date, numerical provider, and adapter-defined category.
- Outputs: Daily derived features and calculation trace.
- Operation: relation selection periodic-region mapping and block assembly
- Parameters: Unresolved.
- Invariants: Wrap-equivalent inputs have equivalent results.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define periodicity, wrap, zero-period, and phase-boundary tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## TMP-023 — Weight an interval event by its local peak, entry, exit or continuing status, then select a bounded set of salient events and domains per period

- Purpose: Weight an interval event by its local peak, entry, exit or continuing status, then select a bounded set of salient events and domains per period.
- Inputs: Interval events, local bins, relevance policy.
- Outputs: Bounded event and category lists per bin.
- Operation: Score peak, entry, exit, or continuation locally.
- Parameters: Local-role weights and selection cap.
- Invariants: Event identity, order, and interval boundaries remain explicit.; Score components and normalization basis remain inspectable.
- Edge cases and failure: Spanning events and ties.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## TMP-024 — Retain considered but rejected peak indices, prominences and rejection reasons for audit and counterfactual replay

- Purpose: Retain considered but rejected peak indices, prominences and rejection reasons for audit and counterfactual replay.
- Inputs: Considered peak indices, prominence, rejection decisions.
- Outputs: Rejected-candidate diagnostic records.
- Operation: Retain all considered peaks and reasons.
- Parameters: Prominence and separation policy.
- Invariants: Unresolved.
- Edge cases and failure: Rejected peaks remain traceable.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Conceptual
- Repository fidelity: conceptual proposal
- Unresolved fields: semantic_invariants, complexity
