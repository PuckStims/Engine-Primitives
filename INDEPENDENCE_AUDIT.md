# Independent repository audit

## Method and scope

The audit compared all 130 registry entries with the executable package symbols and exact test assertions. It checked contract fields for repeated boilerplate, verified every specification heading against the registry, rebuilt and installed all packages without an index, ran the synthetic demos, parsed Python imports and package dependency declarations, and scanned current files, distributions, and reachable Git history. The lexical scan used both direct terms and compound or contextual terms that the earlier exact-word scan missed. Ambiguous mathematical and geographic terms were reviewed by context.

The machine-readable evidence is in IMPLEMENTATION_FIDELITY.json, MECHANISM_DEPENDENCIES.json, ENGINEERING_BACKLOG.json, and VERIFICATION.json. Raw lexical findings and the archival crosswalk remain outside this repository.

## Material findings

1. The previous zero-hit neutrality claim was too broad. Current source files and generated distributions had no direct coupling hits after correction, but the initial reachable local commit retained 16 contract references. That unpushed root commit was amended; the final reachable history scan has zero hits. Copyright attribution remains present in source and distributions.
2. Twenty-three records previously called partial implementations had only prerequisites or related operations in code. For example, FND-002 points to a generic validation error at packages/core/src/engine_primitives/core/contracts.py:5; it has no local-time ambiguity resolution. REL-004 points to undirected connected_components at packages/relations/src/engine_primitives/relations/graph.py:17; it does not traverse directed cycles. TMP-013 points to threshold-based detect_episodes at packages/temporal/src/engine_primitives/temporal/series.py:74; it does not build an interval graph. These records are now specified, with related symbols and test scope retained in the fidelity ledger.
3. The corrected maturity counts are 2 implemented, 6 partially implemented, 97 specified, 21 experimental, and 4 conceptual. Experimental means a research lead; no experimental component is shipped here. All 130 have a disposition.
4. Thirteen former domain-bound exclusions contained reusable computational patterns. Their neutral contracts now specify rule tables, contextual activation, score vectors, event-to-baseline joins, cyclic schedules, hierarchical intervals, trajectory transforms, shared-offset projections, optional feature evaluation, event detector interfaces, and versioned eligibility. Their fixed ontologies, associations, and provider assumptions remain excluded. None was implemented during this audit.
5. Contract boilerplate had overstated specificity. The revised registry explicitly marks 99 parameter contracts, 99 edge/failure contracts, 122 complexity estimates, 48 invariant sets, and 4 output contracts unresolved. These are gaps, not inferred defaults. Executable contracts now describe actual input/output and algorithmic scope; the remaining entries have targeted validation plans where possible.
6. The complexity claim for centered daily decomposition omitted per-day sorting of active signals. Its corrected upper bound is O(D S log S + D W), for D days, S signals, and maximum window width W. The profile type check is O(1); it does not traverse or freeze the parameter mapping.

## Verification and limits

The suite ran 23 tests: 20 ordinary passing tests and 3 expected failures that expose known defects. Nine wheels and nine source distributions built offline, carried copyright notices, and installed into an isolated target. All nine imports resolved from that target. Seven synthetic CLI outputs matched the prior synthetic fixture. This comparison does not establish whole-system equivalence or empirical validity. Static import and dependency checks found no external runtime package or undeclared local package.

The three known defects are zero-strength claim acceptance, mutable methodology parameters, and silent handling of a conflicting repeated event ID. Runtime algorithms were not changed. These defects remain the first hardening tasks.

The scan covers reachable Git history and current distributions; it does not inspect dangling Git objects. Lexical scanning cannot prove the absence of implicit domain assumptions. Unimplemented contracts derived from summarized evidence still need independent input schemas, failure policies, and property tests before promotion to executable packages.

## Next engineering work

ENGINEERING_BACKLOG.json separates correctness prerequisites from independent candidates and dependent extensions. Highest priority is to fix the three known defects, then define canonical event/evidence contracts and typed directional graph rules before adding clustering, conflict, or coherence mechanisms.
