# Known limitations

- Evidence confidence aggregation is a declared combination rule, not a calibrated probability. One independence group may contribute opposing observations.
- The current claim gate can admit zero-strength support when other fields pass its policy. Its result is provisional until the gate is hardened.
- MethodologyProfile is frozen as a dataclass, but its parameters mapping can be mutated after construction.
- Repeating an agent event ID with a conflicting payload silently returns the prior state.
- Temporal data is day-granular and inclusive. There is no sub-day clock, event-specific decay, prominence detector, or multi-mode lifecycle. Centered windows truncate at series edges.
- Criteria scores are pool-relative midrank percentiles. A one-candidate pool maps to 0.5; scores are not calibrated utility.
- Relations connected components are undirected and untyped. Proximity does not imply causality.
- Composition uses flat curated units and seeded variants; it has no hierarchical content planner.
- Persistent state uses a version-1 JSON schema with no migration system.
- The tests cover synthetic contracts and two mathematical identities. They do not establish empirical performance, safety for high-stakes decisions, or broad integration parity.
- Three additional audit tests encode desired contracts as expected failures for the known correctness defects. An overall green test runner therefore does not mean those contracts are satisfied.
- Many specified and experimental mechanisms still lack independent parameter schemas, failure policies, and established complexity; the registry marks those fields unresolved.
- The mechanism catalog includes specified, experimental, conceptual, and excluded capabilities. These are not executable APIs.
