# Contributing computational mechanisms

EnginePrimitives is a growing collection of computational resources. A future project may contribute an algorithm, alternative implementation, mathematical result, test method, negative result, domain adapter, or composition pattern. Contribution does not require adopting EnginePrimitives as a runtime dependency.

## Entry path

1. State the computational question and the behavior actually observed. Keep domain assumptions explicit; a neutral abstraction is optional when it would distort the mechanism.
2. Record inputs, outputs, invariants, edge and failure behavior, parameter choices, and known uncertainty at the level supported by evidence. A research lead may leave fields unresolved.
3. Check for related mechanisms. Preserve materially different algorithms as variants or separate records; do not silently merge them because their outputs look similar.
4. Place the resource where it makes sense: `research/` for leads and experiments, `mechanisms/` for independently understandable collections, `packages/` for justified installable libraries, or `examples/` for compositions. A mechanism can have resources in several places.
5. Add a discoverable registry link and an honest maturity/fidelity label when the resource is ready to be catalogued. A future project may contribute a provisional lead before it has runnable code.
6. Identify rights and privacy constraints before importing code, data or documentation from another project. Preserve required attribution. Do not add a repository-wide open-source license without authorization.

## Optional mechanism page

A useful page usually identifies its purpose, contract, dependencies, variants, validation, and extraction boundary. It may also include code, tests, proofs, references, fixtures, or unresolved questions. This is guidance, not a mandatory template. Mathematical notes and historical reference implementations need different forms.

For a standalone Python reference, prefer a test that succeeds after copying only its directory into a clean location and running with `python -I -S`. A package implementation should document the smallest set of files and adapters a downstream project needs. Runtime coupling is a property to report, not a reason to discard useful material.

## Claims and review

Keep separate claims for **executable behavior**, **fidelity to a target mechanism**, **portability**, and **empirical validity**. Synthetic tests show a specified algorithm operates on those fixtures; they do not prove historical parity, real-world accuracy, or usefulness in every domain. Record rejected cases and failure traces where they illuminate the mechanism.

Compositions in `examples/` may combine resources, but their architecture does not become the default architecture of individual mechanisms. Mechanisms with no current demo or product path remain eligible for preservation and development.
