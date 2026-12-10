# EnginePrimitives

EnginePrimitives is a local-first collection of computational mechanisms, specifications, research leads, standalone references, and Python libraries. The installable libraries include typed records, directed and periodic relations, evidence synthesis, temporal series, multi-criterion ranking, contextual rules, claim policy, procedural composition, and persistent state.

The ten packages install independently, but mechanisms do not have to use those packages. Runtime behavior is deterministic except for composition variants, which require an explicit seed. There is no mandatory network service, language model, or application framework.

## Components

- core: validation, provenance, immutable methodology metadata, canonical event records.
- relations: periodic distance, undirected components, and typed directed graphs.
- evidence: canonical evidence records and independent-group selection with separate support and opposition.
- temporal: daily signal channels, centered smoothing, residuals, and threshold episodes.
- criteria: pool-relative weighted ranking.
- governance: explicit claim eligibility decisions.
- rules: declarative weighted tables with contextual activation and traces.
- composition: claim-gated, seeded semantic unit realization.
- agent: two-mode hysteresis with atomic JSON state persistence.
- demos: seven synthetic CLI demonstrations.

## Quick start

Requires Python 3.11 or later. Build the ten local wheels as described in docs/INSTALL.md, then run:

    python -m engine_primitives.demos all --state-file build/demo-state.json

Run the source test suite:

    python tests/run_tests.py

See docs/API.md for exported functions, docs/ARCHITECTURE.md for package boundaries, and docs/KNOWN_LIMITATIONS.md before using outputs for decisions. MECHANISM_REGISTRY.json distinguishes implemented subsets from specifications and research ideas.

The `mechanisms/` collection contains copyable standalone references and tests. `research/` holds provisional ideas and alternative directions. See docs/D008_RESULTS.md for the preservation checkpoint and docs/CONTRIBUTING_MECHANISMS.md for adding mechanisms from future projects without imposing a shared runtime.

This is research-stage software. It has no empirical accuracy claim or production-readiness claim. Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved. No open-source license has been granted; see docs/LICENSING.md.
"# Engine-Primitives" 
