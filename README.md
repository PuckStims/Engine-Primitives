# EnginePrimitives

EnginePrimitives is a local-first collection of Python libraries for typed computational records, periodic relations, evidence synthesis, temporal series, multi-criterion ranking, claim policy, procedural composition, and persistent state.

The nine packages install independently. Runtime behavior is deterministic except for composition variants, which require an explicit seed. There is no mandatory network service, language model, or application framework.

## Components

- core: validation, provenance, and methodology metadata.
- relations: periodic distance and undirected graph components.
- evidence: independent-group selection with separate support and opposition.
- temporal: daily signal channels, centered smoothing, residuals, and threshold episodes.
- criteria: pool-relative weighted ranking.
- governance: explicit claim eligibility decisions.
- composition: claim-gated, seeded semantic unit realization.
- agent: two-mode hysteresis with atomic JSON state persistence.
- demos: seven synthetic CLI demonstrations.

## Quick start

Requires Python 3.11 or later. Build the nine local wheels as described in docs/INSTALL.md, then run:

    python -m engine_primitives.demos all --state-file build/demo-state.json

Run the source test suite:

    python tests/run_tests.py

See docs/API.md for exported functions, docs/ARCHITECTURE.md for package boundaries, and docs/KNOWN_LIMITATIONS.md before using outputs for decisions. MECHANISM_REGISTRY.json distinguishes implemented subsets from specifications and research ideas.

This is research-stage software. It has no empirical accuracy claim or production-readiness claim. Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved. No open-source license has been granted; see docs/LICENSING.md.
