# Relations computational contracts

Related executable code is recorded separately from implementation of the target contract.

## REL-001 — Periodic distance and tolerance predicate

- Purpose: Periodic distance and tolerance predicate
- Inputs: Periodic positions, positive period, target, and tolerance.
- Outputs: Shortest distance and Boolean target match.
- Operation: Shorter modular arc, then tolerance comparison.
- Parameters: Period, target, tolerance.
- Invariants: Wrap-equivalent inputs have equivalent results.
- Edge cases and failure: Invalid finite range or period raises ValidationError.
- Complexity: O(1).
- Validation: Current synthetic package tests; no whole-system or empirical equivalence claim.
- Maturity: Implemented
- Repository fidelity: complete implementation
- Unresolved fields: none

## REL-002 — Categorical distribution scoring

- Purpose: Categorical distribution scoring
- Inputs: Canonical entity placements
- Outputs: Counts balance and dominance tiers
- Operation: Weighted categorical counts and thresholding
- Parameters: Unresolved.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define tie, missing-feature, weight, and normalization tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## REL-003 — Weighted rule-table classifier

- Purpose: Weighted rule-table classifier
- Inputs: Features, context, and an explicit condition table.
- Outputs: Scores, classes, and matched-rule trace.
- Operation: Evaluate conditions, apply weights, bound scores.
- Parameters: Rules, weights, bounds, tie order.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Missing and conflicting rules.
- Complexity: Not established.
- Validation: Table boundaries and weight sensitivity.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## REL-004 — Directed graph traversal with cycle detection

- Purpose: Directed graph traversal with cycle detection
- Inputs: Directed entity assignment map and rule table.
- Outputs: Chains, roots, cycles, and reciprocal pairs.
- Operation: Traverse a functional directed graph and detect cycles.
- Parameters: Unresolved.
- Invariants: Wrap-equivalent inputs have equivalent results.; Required edge direction and type survive transformation.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define periodicity, wrap, zero-period, and phase-boundary tests.
- Maturity: Specified
- Repository fidelity: related independent implementation
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## REL-005 — Small motif recognition in a typed graph

- Purpose: Small motif recognition in a typed graph
- Inputs: relation graph and placement records
- Outputs: Named motifs with evidence links
- Operation: Connection predicates and subgraph templates
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## REL-006 — Typed pairwise graph feature extraction

- Purpose: Typed pairwise graph feature extraction
- Inputs: Entity positions, relation predicates, and relative-motion records.
- Outputs: Typed pairwise graph features.
- Operation: Normalize tolerances and evaluate relative motion.
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: implemented prerequisite only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## REL-007 — Spatial and categorical salience

- Purpose: Spatial and categorical salience
- Inputs: Positions with declared units and categorical memberships.
- Outputs: Separate proximity and category salience components.
- Operation: Combine distances with weighted category counts.
- Parameters: Distance metric, units, category weights.
- Invariants: Score components and normalization basis remain inspectable.
- Edge cases and failure: Undefined coordinates and missing categories.
- Complexity: Not established.
- Validation: Wrap, units, and missing-category tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## REL-008 — Contextual rule activation

- Purpose: Contextual rule activation
- Inputs: Context, typed features, and guarded rules.
- Outputs: Active rule IDs and evaluation trace.
- Operation: Evaluate predicates with explicit precedence.
- Parameters: Guards, precedence, unknown-context policy.
- Invariants: Unresolved.
- Edge cases and failure: Unknown context must not activate a rule silently.
- Complexity: Not established.
- Validation: Truth table and precedence tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: semantic_invariants, complexity

## REL-009 — Tiered optional feature evaluator

- Purpose: Tiered optional feature evaluator
- Inputs: Optional features, eligibility rules, and context.
- Outputs: Eligible results and rejection reasons.
- Operation: Apply tiered filters before optional relation lookup.
- Parameters: Tier rules and missing-value policy.
- Invariants: Unresolved.
- Edge cases and failure: Absent and ineligible inputs remain distinct.
- Complexity: Not established.
- Validation: Present, absent, and conflicting feature tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: semantic_invariants, complexity

## REL-010 — Event-to-baseline feature join

- Purpose: Event-to-baseline feature join
- Inputs: Stable baseline anchors and typed events.
- Outputs: Event-anchor links with match reasons.
- Operation: Join events to anchors under explicit identity or compatibility rules.
- Parameters: Join keys, tolerance, unmatched policy.
- Invariants: Event identity, order, and interval boundaries remain explicit.
- Edge cases and failure: Duplicate keys and unmatched events.
- Complexity: Not established.
- Validation: Join and tolerance-boundary tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: complexity

## REL-011 — Conditional modular arithmetic features

- Purpose: Conditional modular arithmetic features
- Inputs: Three adapter-selected reference entities, periodic positions, and binary context.
- Outputs: Named derived periodic positions.
- Operation: Modular sums with context-controlled sign choice.
- Parameters: Unresolved.
- Invariants: Wrap-equivalent inputs have equivalent results.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define periodicity, wrap, zero-period, and phase-boundary tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## REL-012 — Bipartite directed interaction graph

- Purpose: Bipartite directed interaction graph
- Inputs: Two baseline payloads
- Outputs: Directed relations and overlays
- Operation: Pairwise circular geometry and region mapping
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## REL-013 — Graph fusion and repeated-motif analysis

- Purpose: Graph fusion and repeated-motif analysis
- Inputs: Two baseline payloads and relationship edges
- Outputs: Composite features and repeated themes
- Operation: Circular midpoint and motif counts
- Parameters: Unresolved.
- Invariants: Required edge direction and type survive transformation.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Specified
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, edge_cases_and_failures, complexity

## REL-014 — Bounded operation-vector aggregation

- Purpose: Bounded operation-vector aggregation
- Inputs: Signal source target relation and confidence
- Outputs: Operation profile coalition counterforce complexity
- Operation: Source/substrate bias vector arithmetic and compatibility
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## REL-015 — Prototype topology predicates

- Purpose: Prototype topology predicates
- Inputs: Signal pairs and state
- Outputs: Boolean eligibility guesses
- Operation: Rule predicates
- Parameters: Unresolved.
- Invariants: Unresolved.
- Edge cases and failure: Unresolved.
- Complexity: Not established.
- Validation: Expected outputs and failure boundaries remain to be specified.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: configurable_parameters, semantic_invariants, edge_cases_and_failures, complexity

## REL-016 — Memoize derived node attributes and pairwise edge reasons across repeated graph builds within one run

- Purpose: Memoize derived node attributes and pairwise edge reasons across repeated graph builds within one run.
- Inputs: Graph inputs and calculation-context key.
- Outputs: Cached node attributes and pairwise edge reasons.
- Operation: Memoize node and pair derivations within one run.
- Parameters: Cache key and invalidation rule.
- Invariants: Required edge direction and type survive transformation.
- Edge cases and failure: Stale context and key collisions.
- Complexity: Not established.
- Validation: Define directedness, missing-node, cycle, and duplicate-edge tests.
- Maturity: Experimental
- Repository fidelity: specification only
- Unresolved fields: complexity
