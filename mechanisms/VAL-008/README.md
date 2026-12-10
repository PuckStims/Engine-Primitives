# VAL-008 — recursive structured vocabulary inspection

This standalone **experimental reference** inspects nested JSON-like records for caller-supplied terms. It reports paths and matched terms without returning text excerpts. It does not include any fixed vocabulary, report schema, score rule, or domain ontology. The broader VAL-008 target also includes schema and score checks; those remain separate and unimplemented here.

`VocabularyPolicy(terms, scan_keys=False, case_sensitive=False)` declares the vocabulary and matching behavior. `inspect_record(value, policy)` traverses dict values, lists and tuples, sorting dict keys for deterministic path order. It returns all case-sensitive or case-insensitive **substring** matches. `enforce_record` raises `VocabularyViolation` carrying the structured violations. Missing `None` and numeric zero do not match. Nonfinite numbers, unsupported objects, nonstring keys and cycles raise `ValueError`.

Substring matching can flag innocent words containing a term. A policy owner must review its vocabulary and false-positive costs; passing this gate is not a claim of factual correctness or safety. Keys are ignored by default and can be inspected explicitly. The reference does not mutate inputs and does not copy matched text into diagnostics.

Run independently: `python -I test_reference.py` from this directory. It uses only Python's standard library and is checked by the repository extraction test after copying this directory alone.

Traversal is `O(NT)` in the size of the structured record and number of terms, excluding substring-search implementation cost, with `O(D+V)` recursion/trace memory for depth `D` and `V` violations. Tests cover nested paths, deterministic order, key policy, substring behavior, missing values, nonfinite values, unsupported types, cycles, and explicit failure.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved. No open-source license has been granted.
