# TMP-009 — deterministic cyclic scheduling

This is a standalone **experimental reference implementation** of a neutral cyclic scheduler. Copy this directory into another project; it imports only Python's standard library. It is not a substitute for any domain-specific calendar, clock conversion, or historically defined period rule.

`CyclicSchedule(epoch, period, phases)` accepts integer or exact `Fraction` coordinates. The period is positive; ordered phase weights are positive and sum exactly to one. `phase_at(t)` returns the complete phase containing `t`. `segments(start, end)` partitions the half-open query interval `[start, end)` into clipped segments with cycle and phase indices. Boundaries belong to the next phase. Negative coordinates use mathematical floor division, so cycles before the epoch are defined.

The algorithm uses exact rational arithmetic to avoid floating boundary drift. It does not convert calendar timestamps, handle time zones, infer phase order, or implement hierarchical subdivisions (`TMP-010`). Callers choose units, epoch, phase names, weights, and interpretation.

Run independently: `python -I test_reference.py` from this directory. The test file adds its own directory to the import path, so it also runs after the directory is copied elsewhere without EnginePrimitives.

Complexity: `phase_at` is `O(K)` for `K` phases; `segments` is `O(SK)` for `S` emitted segments. These are algorithmic bounds, not benchmarks. Synthetic tests cover exact partition, periodicity, negative cycles, boundaries, invalid policies, and zero-length queries. No equivalence to an archival implementation or empirical validation is claimed.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved. No open-source license has been granted.
