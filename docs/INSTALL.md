# Build and install

Python 3.11+ and pip are required. Runtime dependencies are the Python standard library and the local component wheels. No external service is required.

From the repository root, build wheels in dependency order:

    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/core
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/relations
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/evidence
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/temporal
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/criteria
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/governance
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/composition
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/agent
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/rules
    python -m pip wheel --no-index --no-deps --no-build-isolation --wheel-dir build/wheels packages/demos

Then install into an isolated target:

    python -m pip install --no-index --find-links build/wheels --target build/install engine-primitives-demos engine-primitives-rules

Set PYTHONPATH to build/install or activate an isolated environment, then run python -m engine_primitives.demos all --state-file build/demo-state.json.

The source test runner adds package source paths explicitly and does not need installation. Build output belongs in build/ and is ignored by Git.

Standalone resources under `mechanisms/` do not require these wheels. Copy an individual mechanism directory and run its local `test_reference.py` with Python's standard library; its README states any additional requirements. The repository extraction test checks selected pilots under isolated Python with site packages disabled.
