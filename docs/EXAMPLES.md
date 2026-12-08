# Synthetic demonstrations

The demos package provides seven local examples using equipment monitoring, service selection, and graph data. Fixtures are in packages/demos/src/engine_primitives/demos/fixtures.

With the packages installed, run:

    python -m engine_primitives.demos evidence
    python -m engine_primitives.demos temporal
    python -m engine_primitives.demos criteria
    python -m engine_primitives.demos governance
    python -m engine_primitives.demos narrative
    python -m engine_primitives.demos relations
    python -m engine_primitives.demos agent --state-file build/agent-state.json

The all option runs every example and also requires --state-file. The JSON output includes intermediate states and provenance where the API provides them. The narrative example withholds a unit when its claim is ineligible.
