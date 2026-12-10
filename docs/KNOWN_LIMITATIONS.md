# Known limitations

- Evidence confidence aggregation is a declared combination rule, not a calibrated probability. One independence group may contribute opposing observations.
- The claim gate rejects zero-strength support but still has no persistent attempt ledger.
- Methodology profiles snapshot finite JSON-like parameters; callers govern methodology version changes. Fingerprints do not imply methodological validity.
- Agent state rejects conflicting replays. Legacy persisted states with events but no fingerprints require explicit migration; no migration tool is provided.
- Temporal data is day-granular and inclusive. There is no sub-day clock, event-specific decay, prominence detector, or multi-mode lifecycle. Centered windows truncate at series edges.
- Criteria scores are pool-relative midrank percentiles. A one-candidate pool maps to 0.5; scores are not calibrated utility.
- Relations connected components are undirected and untyped. Proximity does not imply causality.
- Composition uses flat curated units and seeded variants; it has no hierarchical content planner.
- Canonical intervals are closed at both ends. Event/evidence schemas require explicit stable IDs and source relationships; no heterogeneous source adapters or automatic independence inference are provided.
- The rule table exposes raw scores, clamped scores, bounds and per-rule contributions, but does not normalize against a reference population.
- Directed cycle enumeration can be exponential on dense graphs. The functional assignment adapter and specialized chain/root/reciprocal outputs remain unimplemented.
- Shared-origin components do not compute evidence coherence or deduplicated claim support.
- The tests cover synthetic contracts and two mathematical identities. They do not establish empirical performance, safety for high-stakes decisions, or broad integration parity.
- The three prior expected failures are ordinary passing regression tests. Synthetic tests do not establish empirical validity or broad integration parity.
- Many specified and experimental mechanisms still lack independent parameter schemas, failure policies, and established complexity; the registry marks those fields unresolved.
- The mechanism catalog includes specified, experimental, conceptual, and excluded capabilities. These are not executable APIs.
