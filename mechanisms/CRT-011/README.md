# CRT-011 — two-pass ranked selection under diversity caps

This directory holds a standalone **experimental reference implementation** for deterministic two-pass ranked selection under explicit per-label diversity caps. Copy this directory into another project; it imports only Python's standard library and has no `engine_primitives` dependencies. It does **not** claim behavioral equivalence to any archived implementation.

## Contract

`select_diverse(candidates, policy)` accepts unique `Candidate(candidate_id, score, labels)` records and a `DiversityPolicy(limit, caps, relaxed_dimensions)`.

- **Ranking and ties**: Candidates are sorted by descending caller-provided finite `score`, then ascending `candidate_id`. Scores are never normalized, and no independence between labels or candidates is inferred.
- **Dimensions and labels**: Dimension names (such as `entity`, `family`, or `type`) and label names are caller-supplied nonempty strings, not a hardcoded ontology. Each candidate may carry zero or more labels in any dimension. Duplicate labels within the same candidate dimension are deduplicated.
- **Pass 1 (strict)**: Considers candidates in rank order until `limit` selections are reached or the pool is scanned. A candidate is rejected if any `(dimension, label)` cap in `policy.caps` is already at or above its limit.
- **Pass 2 (relaxed backfill)**: If fewer than `limit` candidates were selected in Pass 1, unselected candidates are reconsidered in rank order. Caps for dimensions in `policy.relaxed_dimensions` are waived in Pass 2; caps in all other dimensions remain enforced against cumulative counts from both passes. Already-selected candidates are never reconsidered or duplicated.
- **Trace**: `SelectionResult` preserves `selected` (in selection order: Pass 1 selections followed by Pass 2 selections), `trace`, `pass1_trace`, `pass2_trace`, cumulative `counts`, `limit`, and `exhausted` (`len(selected) < limit`). Every considered candidate/pass records `rank`, `pass_number`, `selected`, `reason`, `blocking_caps` (all caps responsible for rejection, sorted by `(dimension, label)`), and `waived_caps` (relaxed caps exceeded in Pass 2).

## Edge cases and policy boundaries

- **Missing labels**: Omitting a dimension or supplying `()` means zero labels in that dimension; no per-label cap applies there and no synthetic label is created.
- **Unknown labels**: Labels absent from `policy.caps[dimension]` (or dimensions absent from `policy.caps`) are uncapped. Dimensions listed in `relaxed_dimensions` that do not appear in `caps` are valid no-ops.
- **Exhausted pools**: If fewer than `limit` candidates satisfy persistent caps (or the pool has fewer than `limit` items), all eligible items are returned with `exhausted=True`.
- **Validation failures (`ValueError`)**: Duplicate `candidate_id` values; empty/whitespace IDs, dimension names, or labels; nonfinite, boolean, or non-numeric scores; non-positive or non-integer `limit`; negative, boolean, or non-integer caps; invalid container types. Zero caps (`cap == 0`) are permitted as strict Pass 1 exclusions that may be relaxed in Pass 2.
- **Stopping on full budget**: Scanning stops as soon as `limit` candidates are selected; unreached tail candidates are not considered and do not appear in `trace`.

## Complexity and known limitations

- Time complexity is `O(N log N + N * L log L)` for `N` candidates with at most `L` labels per candidate (sorting the ranked pool plus deterministic sorting of per-candidate labels/violations); space complexity is `O(N * L + N)`. These are algorithmic bounds, not benchmarks.
- Unresolved in the neutral specification and explicitly chosen by this reference (rather than invented domain rules): unknown labels default to uncapped (no rejection or shared default cap), Pass 2 relaxation waives caps completely rather than applying a secondary cap table, `selected` preserves selection order rather than re-sorting jointly by score, and unreached tail candidates after `limit` is filled are omitted from `trace`.

Run independently: `python -I test_reference.py` from this directory. The test file prepends only its own directory to `sys.path`, so it runs after copying this directory elsewhere without EnginePrimitives.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved. No open-source license has been granted.
