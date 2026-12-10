# Mechanism collection

Each directory is an independently understandable computational resource. A directory may contain a specification, one or more implementations, tests, mathematical notes, references, or only a research question. There is no required common runtime or mandatory file template.

Reference implementations in this collection favor direct extraction: a future project should be able to copy a mechanism directory, run its local tests, and adapt its ontology without installing EnginePrimitives. Package implementations under `packages/` remain useful when shared dependencies are justified; a mechanism page may link to them without adopting their runtime.

Mechanism identity, implementation maturity, fidelity, and validation scope are separate claims. Similar mechanisms should remain separate until equivalence is demonstrated. New mechanisms from future projects can enter as provisional research leads, alternate variants, or tested references; they do not need an archival predecessor.

Current pilots: `TMP-009` deterministic cyclic scheduling, `TMP-018` inspectable peak detection, `VAL-008` recursive structured inspection, and `CRT-011` diversity-capped selection. These pages do not replace the 130-record `MECHANISM_REGISTRY.json`.
