# Directive 008 architecture decisions

## Keep

- Installable packages remain useful executable resources with public APIs and tests. They are one asset type in this repository, not the required runtime for all mechanisms.
- The existing registry remains a navigational index across 130 records. Experimental references and research leads retain separate, conservative labels; broad catalog churn is deferred.
- Related algorithms remain distinct until their contracts and outputs establish equivalence. The standalone peak reference does not replace the existing threshold episode detector or a richer historical peak-window engine.

## Change

- Introduce `mechanisms/` for copyable standalone resources and `research/PROVISIONAL_PATTERNS.md` for leads that are not yet mature registry entries. No uniform mechanism template is enforced.
- Record implementation, fidelity, portability and validation as separate claims on pilot records. An implementation can be executable and extractable while historical parity and empirical accuracy remain unproven.
- Test extractability by copying a mechanism directory to a temporary location and executing its tests under isolated Python without site packages. This is a concrete adoption test for downstream projects.
- Accept future mechanisms from independent projects through the contribution path in `CONTRIBUTING_MECHANISMS.md`, subject to ownership, privacy and semantic review. An archival predecessor is not required.

## Postpone

- Evidence currently imports Relations for optional shared-origin grouping. An optional bridge could remove that installation dependency, but changing an established package boundary during this preservation wave would risk unnecessary API churn. Revisit with a targeted compatibility test.
- Existing package-level Core dependencies remain while their utility is established. Standalone references demonstrate that useful algorithms need not inherit them.
- No mass migration of 130 records into directories, no universal runtime, no single application architecture, and no product-specific ontology in foundational code.
- The preserved archive still has shallow semantic coverage in portions of code, structured content and historical revisions. Continue risk-ranked read-only review rather than treating the crosswalk as proof of exhaustive recovery.

The pilot directions are deliberately different: exact cyclic partitioning, ranked diversity selection, peak diagnostics, and structured validation. Their ability to be extracted independently is more informative for this repository than their ability to share a demo runtime.
