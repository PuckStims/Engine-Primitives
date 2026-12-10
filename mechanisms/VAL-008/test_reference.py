"""Standalone synthetic tests for structured vocabulary inspection."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reference import (VocabularyPolicy, VocabularyViolation,
                       enforce_record, inspect_record)


class VocabularyReferenceTests(unittest.TestCase):
    def test_nested_paths_and_deterministic_order(self):
        policy = VocabularyPolicy(("draft", "placeholder"))
        first = {"z": [{"body": "DRAFT text"}], "a": ("clean", "placeholder value")}
        second = {"a": ("clean", "placeholder value"), "z": [{"body": "DRAFT text"}]}
        left = inspect_record(first, policy)
        self.assertEqual(left, inspect_record(second, policy))
        self.assertEqual(tuple(row.path for row in left.violations), (("a", 1), ("z", 0, "body")))
        self.assertEqual(tuple(row.term for row in left.violations), ("placeholder", "draft"))
        with self.assertRaises(VocabularyViolation) as caught:
            enforce_record(first, policy)
        self.assertEqual(caught.exception.violations, left.violations)

    def test_keys_missing_and_substring_behavior(self):
        value = {"draft_key": None, "safe": "redrafting"}
        self.assertEqual(tuple(row.field for row in inspect_record(value, VocabularyPolicy(("draft",))).violations), ("value",))
        self.assertEqual(tuple(row.field for row in inspect_record(value, VocabularyPolicy(("draft",), scan_keys=True)).violations), ("key", "value"))
        self.assertTrue(inspect_record({"a": None, "b": 0}, VocabularyPolicy(("draft",))).allowed)
        self.assertTrue(inspect_record("DRAFT", VocabularyPolicy(("draft",), case_sensitive=True)).allowed)

    def test_invalid_and_cyclic_inputs(self):
        for terms in ((), ("",), ("draft", "DRAFT")):
            with self.assertRaises(ValueError):
                VocabularyPolicy(terms)
        cyclic = []
        cyclic.append(cyclic)
        for item in (cyclic, {"x": float("nan")}, {"x": object()}, {1: "text"}):
            with self.assertRaises(ValueError):
                inspect_record(item, VocabularyPolicy(("draft",)))


if __name__ == "__main__":
    unittest.main()
