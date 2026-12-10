# Architecture

This repository is a compositional resource library. The installable package graph below describes one set of implementations; it is not a required runtime architecture for mechanisms in `mechanisms/` or `research/`. Copyable references can stand alone, and future projects may adapt them without depending on EnginePrimitives.

The packages use Python 3.11+ and standard-library runtime code. Each package has its own pyproject.toml and bundled standard-library build backend.

Dependency graph:

    core -> relations, temporal, criteria, agent, rules
    core + relations -> evidence
    core + evidence -> governance
    core + governance -> composition
    all component packages -> demos

No component imports demos. No runtime package reads the mechanism registry, research notes, or a sibling source tree. Calculation, eligibility policy, composition, and presentation are separate APIs.

Optional composition examples test interoperability without defining a flagship workflow. The evidence package currently imports Relations for shared-origin graph grouping; this optional bridge is a candidate for separation when that boundary is next changed. Mechanism collections preserve variants and counterexamples independently of package consolidation.

Computational boundaries:

- Provenance records identify source, method, version, and record without asserting that a method is empirically valid.
- Canonical event/evidence records distinguish absent, unavailable, neutral and zero values; callers assign source independence.
- Directed graphs preserve type and direction; shared-origin grouping uses only explicit provenance links.
- Contextual rules are versioned data, evaluated without dynamic code execution.
- Evidence keeps polarity, intensity, confidence, relevance, independence groups, and suppressed duplicates separate.
- Temporal processing keeps structural and trigger channels separate, then exposes raw, smooth, baseline, residual, and contributors.
- Criteria performs pool-relative midrank normalization; it does not produce calibrated utility.
- Governance records an eligibility decision and reasons; composition consumes that decision and requires a seed for variant choice.
- Agent persistence uses local JSON and atomic replacement. It does not share state with evidence or composition unless a caller explicitly connects them.

All thresholds and weights in the executable APIs are caller inputs or synthetic fixture values. Fixed code-level conventions, such as the two temporal roles and two agent modes, are documented limits rather than universal ontologies.
