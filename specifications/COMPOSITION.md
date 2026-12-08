# Composition computational contracts

Related executable code is recorded separately from implementation of the target contract.

## CMP-001 — Evidence-preserving layered projection

- Purpose: Evidence-preserving layered projection
- Inputs: baseline payload report type formula outputs
- Outputs: Layered bundle routing and trace
- Operation: Conditional surface projection with source metadata
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define frame, unit, wrap, and degenerate-geometry tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CMP-002 — Recency-aware constrained content selection

- Purpose: Recency-aware constrained content selection
- Inputs: Conditions, content variants, and previously selected IDs.
- Outputs: Varied content units with selection trace.
- Operation: Apply recency penalties, overuse budgets, duplicate suppression.
- Parameters: Unresolved.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define selection trace, missing-leaf, and fallback-exhaustion tests.
- Maturity: Specified
- Repository fidelity: related independent implementation
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CMP-003 — Evidence-to-presentation projection

- Purpose: Evidence-to-presentation projection
- Inputs: Forecast synthesis sidecar content pack
- Outputs: Client cards and fallback surface
- Operation: Eligibility and fallback routing
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define selection trace, missing-leaf, and fallback-exhaustion tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CMP-004 — Plugin interface and dispatch registry

- Purpose: Plugin interface and dispatch registry
- Inputs: Canonical report type and request
- Outputs: Product context and output artifacts
- Operation: Registry lookup and facade dispatch
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CMP-005 — Rule-based content router

- Purpose: Rule-based content router
- Inputs: Semantic units, eligibility decisions, integer seed.
- Outputs: Selected and withheld IDs; hierarchical routing absent.
- Operation: Sort priority/ID and admit only eligible claims.
- Parameters: Priority, eligibility map, seed.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Missing eligibility withholds; missing selected unit fails.
- Complexity: O(U log U) plus supporting-ID aggregation.
- Validation: Current synthetic package tests; no whole-system or empirical equivalence claim.
- Maturity: Partially implemented
- Repository fidelity: genuine partial implementation
- Unresolved fields: none

## CMP-006 — Semantic feature projection

- Purpose: Semantic feature projection
- Inputs: baseline indexes and report type
- Outputs: Report-ready variables
- Operation: Derived feature naming and fallback
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define selection trace, missing-leaf, and fallback-exhaustion tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CMP-007 — Declarative content decision tables

- Purpose: Declarative content decision tables
- Inputs: Computed selectors and content decision tables.
- Outputs: Selected leaves with rule metadata.
- Operation: Nested table lookup with ordered fallback.
- Parameters: Unresolved.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define selection trace, missing-leaf, and fallback-exhaustion tests.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CMP-008 — Procedural explanation planning

- Purpose: Procedural explanation planning
- Inputs: Pair payload topic map and content leaves
- Outputs: Ordered narrative sections
- Operation: Evidence grouping polarity selection and prose composition
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define duplicate, opposing, missing, and provenance-preservation tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CMP-009 — Expert-system explanation assembly

- Purpose: Expert-system explanation assembly
- Inputs: Scored modes source evidence and content pack
- Outputs: Typed report with validated blocks
- Operation: Contribution tracking and schema validation
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CMP-010 — Typed report AST

- Purpose: Typed report AST
- Inputs: Composition context and typed block builders.
- Outputs: Document tree with typed nodes and provenance.
- Operation: Dispatch composers and construct typed blocks.
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CMP-011 — Multi-clock state fusion

- Purpose: Multi-clock state fusion
- Inputs: Adapter-supplied cyclic periods, normalized signals, and windows.
- Outputs: Chapters and convergence composition
- Operation: Temporal overlap coherence graph and method diversity
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.; Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CMP-012 — Multi-layer narrative section planner

- Purpose: Multi-layer narrative section planner
- Inputs: baseline indexes and content blocks
- Outputs: Ordered contextual sections with traceable inputs; ontology unresolved.
- Operation: Tier routing motif detection and narrative assembly
- Parameters: Unresolved.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: output_contract, configurable_parameters, edge_cases_and_failures, complexity

## CMP-013 — Aggregate context summary

- Purpose: Aggregate context summary
- Inputs: Daily derived features and adapter-defined topic labels.
- Outputs: Weather reading and caption
- Operation: Theme priority and prose assembly
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CMP-014 — Score-to-report projection

- Purpose: Score-to-report projection
- Inputs: Variables indexes and baseline payload
- Outputs: Report context sections
- Operation: Dimension routing and content selection
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.; Selection and presentation retain an input trace.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CMP-015 — Declarative service catalog

- Purpose: Declarative service catalog
- Inputs: Report key
- Outputs: Definition availability and input fields
- Operation: Registry metadata and availability flag
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CMP-016 — Prompt pack assembly

- Purpose: Prompt pack assembly
- Inputs: Report page context
- Outputs: Prompt groups and text
- Operation: Static grouping and template composition
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CMP-017 — Polymorphic evidence-to-report adapters

- Purpose: Polymorphic evidence-to-report adapters
- Inputs: Location evidence and content pack
- Outputs: Section contexts and technical appendix
- Operation: Evidence ID routing and draft fallback
- Parameters: Unresolved.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define selection trace, missing-leaf, and fallback-exhaustion tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## CMP-018 — Deterministic batch publishing

- Purpose: Deterministic batch publishing
- Inputs: Date window signs and card templates
- Outputs: Grid assets and briefing frames
- Operation: Date expansion HTML parsing and layout measurement
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## CMP-019 — Hierarchical content lookup that prefers named-specific leaves, then generic strength, then global fallback, failing when no structured fallback exists

- Purpose: Hierarchical content lookup that prefers named-specific leaves, then generic strength, then global fallback, failing when no structured fallback exists.
- Inputs: Specific and generic content keys plus fallback table.
- Outputs: First eligible leaf or explicit exhaustion.
- Operation: Search an ordered specificity lattice.
- Parameters: Precedence and fallback levels.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Missing structured fallback fails.
- Complexity: Not established.
- Validation: Define selection trace, missing-leaf, and fallback-exhaustion tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## CMP-020 — Manifest-or-filename discovery, class-based HTML extraction, required-set completeness gate, and deterministic batch layout

- Purpose: Manifest-or-filename discovery, class-based HTML extraction, required-set completeness gate, and deterministic batch layout.
- Inputs: Manifest or files, required categories, structured HTML.
- Outputs: Completeness result and deterministic grid.
- Operation: Discover, extract, gate completeness, lay out records.
- Parameters: Discovery rules, selectors, required set.
- Invariants: Unresolved.
- Edge cases and failure: Missing or duplicate required records.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: semantic_invariants, complexity

## CMP-021 — Separately construct blend grammar, operating tension, pressure cascade, misread lenses, context statements, restoration matrix and evidence appendix

- Purpose: Separately construct blend grammar, operating tension, pressure cascade, misread lenses, context statements, restoration matrix and evidence appendix.
- Inputs: Typed evidence and seven projection slots.
- Outputs: Seven separate intermediate projections with source links.
- Operation: Build distinct projections without collapsing semantics.
- Parameters: Projection schema and precedence.
- Invariants: Confidence and magnitude remain distinct; opposition is preserved.
- Edge cases and failure: Missing and contradictory evidence.
- Complexity: Not established.
- Validation: Define frame, unit, wrap, and degenerate-geometry tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: complexity

## CMP-022 — Transform context sections into an intermediate document with named parity requirements for later rendering

- Purpose: Transform context sections into an intermediate document with named parity requirements for later rendering.
- Inputs: Typed context sections and parity requirements.
- Outputs: Document tree with required-field trace.
- Operation: Map sections to nodes and check parity.
- Parameters: Required-field manifest.
- Invariants: Selection and presentation retain an input trace.
- Edge cases and failure: Missing or duplicate required fields.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity
