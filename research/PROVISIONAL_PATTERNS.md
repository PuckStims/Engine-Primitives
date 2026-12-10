# Provisional computational patterns

This page holds candidate mechanisms from a bounded preservation review. They are **research leads**, not implementations or complete fidelity claims. Detailed archival provenance remains in the separate control ledger. No original content payload is required by this repository.

| Lead | Computational question | Possible relationship | Verification needed |
| --- | --- | --- | --- |
| R008-001 Staged candidate enrichment | Can a system score all candidates cheaply, select a bounded set, then compute expensive detail only for selected records without changing the selection? | Ranking and diversity selection | Define score/detail separation, cost model, and invariance tests. |
| R008-002 Post-selection weighted label consensus | How should scores for labels be pooled across a selected set when labels are sparse, tied or incomparable? | Score vectors and context summaries | Specify missing, negative, tie and calibration policies. |
| R008-003 Precedence-based portfolio classification | Can ordered, inspectable conditions classify a set using category counts, outliers and diversity? | Contextual rules | Externalize thresholds and preserve rule order; test conflicting conditions. |
| R008-004 Offline dependency virtualization | How can deterministic in-memory providers replace optional services in tests without contaminating other tests? | Validation tooling | Define setup/teardown, module isolation, and failure-injection tests. |
| R008-005 Multi-level curated content fallback | How should a selector traverse specific, family, and global fallback levels while isolating returned values from cached source data? | Hierarchical content lookup | Compare alternative fallback orders and missing-branch behavior before consolidation. |
| R008-006 Curated content completeness gate | When should incomplete authored records fail rather than silently fall back? | Data validation and content routing | Specify required fields, blank semantics and cache mutation policy. |
| R008-007 Draft-aware semantic-unit projection | Which draft, claim-level and evidence-requirement fields should survive preparation for presentation? | Evidence projection and typed document models | Verify whether annotations actually govern release or only inform rendering. |

These leads can become separate mechanism records, variants of existing mechanisms, or remain research notes. Their disposition should follow a targeted contract review; similarity alone does not justify consolidation.
