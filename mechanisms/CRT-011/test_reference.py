"""Standalone unit tests for two-pass diversity-capped ranked selection.

Copyright (c) 2026 Ksisti-Puck LLC. All rights reserved.
No open-source license has been granted.
"""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reference import (
    CapConstraint,
    Candidate,
    DiversityPolicy,
    select_diverse,
)


class DiversitySelectionTests(unittest.TestCase):
    def test_strict_caps_fill_limit_in_pass_one(self):
        candidates = [
            Candidate("c1", 10.0, {"entity": "e1", "family": "f1"}),
            Candidate("c2", 9.0, {"entity": "e1", "family": "f2"}),
            Candidate("c3", 8.0, {"entity": "e2", "family": "f1"}),
            Candidate("c4", 7.0, {"entity": "e2", "family": "f2"}),
            Candidate("c5", 6.0, {"entity": "e3", "family": "f3"}),
        ]
        policy = DiversityPolicy(
            limit=3,
            caps={"entity": {"e1": 1, "e2": 1}, "family": {"f1": 1}},
            relaxed_dimensions=("family",),
        )
        result = select_diverse(candidates, policy)
        self.assertEqual([c.candidate_id for c in result.selected], ["c1", "c4", "c5"])
        self.assertFalse(result.exhausted)
        self.assertEqual(result.pass2_trace, ())
        self.assertEqual(
            [(d.candidate_id, d.pass_number, d.selected) for d in result.pass1_trace],
            [
                ("c1", 1, True),
                ("c2", 1, False),
                ("c3", 1, False),
                ("c4", 1, True),
                ("c5", 1, True),
            ],
        )

    def test_relaxed_and_persistent_caps_across_passes(self):
        candidates = [
            Candidate("c1", 10.0, {"entity": "e1", "family": "f1", "type": "t1"}),
            Candidate("c2", 9.0, {"entity": "e1", "family": "f2", "type": "t1"}),
            Candidate("c3", 8.0, {"entity": "e2", "family": "f1", "type": "t1"}),
            Candidate("c4", 7.0, {"entity": "e2", "family": "f2", "type": "t2"}),
            Candidate("c5", 6.0, {"entity": "e3", "family": "f1", "type": "t2"}),
        ]
        policy = DiversityPolicy(
            limit=4,
            caps={
                "entity": {"e1": 1, "e2": 2, "e3": 1},
                "family": {"f1": 1},
                "type": {"t1": 1},
            },
            relaxed_dimensions=("family",),
        )
        result = select_diverse(candidates, policy)
        # Pass 1 selects c1 (e1=1, f1=1, t1=1) and c4 (e2=1, f2=1, t2=1).
        # c2 is blocked by entity:e1 and type:t1; c3 by family:f1 and type:t1; c5 by family:f1.
        # Pass 2 relaxes family only; entity and type stay enforced!
        # c2 blocked by entity:e1 & type:t1; c3 blocked by type:t1; c5 selected!
        self.assertEqual([c.candidate_id for c in result.selected], ["c1", "c4", "c5"])
        self.assertTrue(result.exhausted)
        self.assertEqual(len({c.candidate_id for c in result.selected}), len(result.selected))
        self.assertEqual(dict(result.counts["family"]), {"f1": 2, "f2": 1})
        self.assertEqual(dict(result.counts["type"]), {"t1": 1, "t2": 2})

        pass2_by_id = {d.candidate_id: d for d in result.pass2_trace}
        self.assertNotIn("c1", pass2_by_id)
        self.assertNotIn("c4", pass2_by_id)
        self.assertEqual(
            pass2_by_id["c2"].blocking_caps,
            (
                CapConstraint("entity", "e1", 1, 1),
                CapConstraint("type", "t1", 1, 1),
            ),
        )
        self.assertEqual(pass2_by_id["c3"].blocking_caps, (CapConstraint("type", "t1", 1, 1),))
        self.assertEqual(pass2_by_id["c3"].waived_caps, (CapConstraint("family", "f1", 1, 1),))
        self.assertTrue(pass2_by_id["c5"].selected)
        self.assertEqual(pass2_by_id["c5"].reason, "selected_relaxed")
        self.assertEqual(pass2_by_id["c5"].waived_caps, (CapConstraint("family", "f1", 1, 1),))

    def test_pass_two_fills_remaining_slots_without_duplication(self):
        candidates = [
            Candidate("a", 5.0, {"sector": "s1"}),
            Candidate("b", 4.0, {"sector": "s1"}),
            Candidate("c", 3.0, {"sector": "s2"}),
        ]
        policy = DiversityPolicy(limit=3, caps={"sector": {"s1": 1}}, relaxed_dimensions=("sector",))
        result = select_diverse(candidates, policy)
        self.assertEqual([c.candidate_id for c in result.selected], ["a", "c", "b"])
        self.assertFalse(result.exhausted)
        self.assertEqual(
            [(d.candidate_id, d.pass_number, d.selected, d.reason) for d in result.trace],
            [
                ("a", 1, True, "selected"),
                ("b", 1, False, "cap_exceeded"),
                ("c", 1, True, "selected"),
                ("b", 2, True, "selected_relaxed"),
            ],
        )

    def test_deterministic_tie_order_and_unnormalized_negative_scores(self):
        cands_a = [
            Candidate("id-b", -2.5, {"group": "g1"}),
            Candidate("id-a", -2.5, {"group": "g1"}),
            Candidate("id-c", 0.0, {"group": "g2"}),
        ]
        cands_b = list(reversed(cands_a))
        policy = DiversityPolicy(limit=3, caps={"group": {"g1": 1}}, relaxed_dimensions=("group",))
        res_a = select_diverse(cands_a, policy)
        res_b = select_diverse(cands_b, policy)
        self.assertEqual(res_a, res_b)
        self.assertEqual([c.candidate_id for c in res_a.selected], ["id-c", "id-a", "id-b"])
        self.assertEqual([c.score for c in res_a.selected], [0.0, -2.5, -2.5])
        self.assertEqual([d.rank for d in res_a.pass1_trace], [1, 2, 3])

    def test_missing_labels_unknown_labels_multi_labels_and_zero_cap(self):
        candidates = [
            Candidate("missing-all", 10.0),
            Candidate("empty-dim", 9.0, {"entity": (), "custom_dim": ("u1", "u1")}),
            Candidate("unknown-label", 8.0, {"entity": "unlisted"}),
            Candidate("zero-capped", 7.0, {"entity": "blocked_first"}),
            Candidate("multi-label", 6.0, {"entity": ("e1", "e2")}),
            Candidate("e1-again", 5.0, {"entity": "e1"}),
        ]
        policy = DiversityPolicy(
            limit=6,
            caps={"entity": {"blocked_first": 0, "e1": 1, "e2": 1}},
            relaxed_dimensions=("entity",),
        )
        result = select_diverse(candidates, policy)
        self.assertEqual(
            [c.candidate_id for c in result.selected],
            ["missing-all", "empty-dim", "unknown-label", "multi-label", "zero-capped", "e1-again"],
        )
        self.assertEqual(dict(result.counts["custom_dim"]), {"u1": 1})
        self.assertEqual(dict(result.counts["entity"]), {"blocked_first": 1, "e1": 2, "e2": 1, "unlisted": 1})

    def test_exhausted_empty_pool_and_multiple_blocking_caps(self):
        empty = select_diverse([], DiversityPolicy(limit=2))
        self.assertEqual(empty.selected, ())
        self.assertEqual(empty.trace, ())
        self.assertTrue(empty.exhausted)

        candidates = [
            Candidate("top", 10.0, {"dim_b": "b1", "dim_a": "a1"}),
            Candidate("dup_both", 9.0, {"dim_b": "b1", "dim_a": "a1"}),
        ]
        policy = DiversityPolicy(limit=2, caps={"dim_a": {"a1": 1}, "dim_b": {"b1": 1}})
        result = select_diverse(candidates, policy)
        self.assertEqual([c.candidate_id for c in result.selected], ["top"])
        self.assertTrue(result.exhausted)
        # Blocking caps are sorted deterministically by (dimension, label) in both passes.
        expected_blocking = (
            CapConstraint("dim_a", "a1", 1, 1),
            CapConstraint("dim_b", "b1", 1, 1),
        )
        self.assertEqual(result.pass1_trace[1].blocking_caps, expected_blocking)
        self.assertEqual(result.pass2_trace[0].blocking_caps, expected_blocking)

    def test_duplicate_ids_malformed_scores_and_invalid_policies(self):
        policy = DiversityPolicy(limit=2)
        with self.assertRaises(ValueError):
            select_diverse(
                [Candidate("dup", 1.0), Candidate("dup", 2.0)],
                policy,
            )

        for bad_score in (float("nan"), float("inf"), float("-inf"), True, False, "1.0", None, 10**400):
            with self.assertRaises(ValueError):
                Candidate("bad", bad_score)

        for bad_id in ("", "   ", None, 123):
            with self.assertRaises(ValueError):
                Candidate(bad_id, 1.0)

        with self.assertRaises(ValueError):
            Candidate("bad-labels", 1.0, labels={"entity": [123]})
        with self.assertRaises(ValueError):
            Candidate("bad-labels-empty", 1.0, labels={"entity": ""})
        with self.assertRaises(ValueError):
            Candidate("bad-labels-type", 1.0, labels="entity")

        for bad_limit in (0, -1, True, 1.5, None):
            with self.assertRaises(ValueError):
                DiversityPolicy(limit=bad_limit)

        for bad_caps in (
            {"entity": {"e1": -1}},
            {"entity": {"e1": True}},
            {"entity": {"e1": 1.5}},
            {"": {"e1": 1}},
            {"entity": {"": 1}},
            {"entity": "not-a-mapping"},
            "not-a-mapping",
        ):
            with self.assertRaises(ValueError):
                DiversityPolicy(limit=1, caps=bad_caps)

        for bad_relaxed in ("family", {"family": 1}, ("",)):
            with self.assertRaises(ValueError):
                DiversityPolicy(limit=1, relaxed_dimensions=bad_relaxed)

    def test_caller_dict_mutation_does_not_affect_policy_or_candidate(self):
        raw_labels = {"entity": ["e1"]}
        raw_caps = {"entity": {"e1": 1}}
        cand = Candidate("c1", 1.0, raw_labels)
        policy = DiversityPolicy(limit=2, caps=raw_caps)
        raw_labels["entity"].append("e2")
        raw_caps["entity"]["e1"] = 99
        self.assertEqual(cand.labels["entity"], ("e1",))
        self.assertEqual(policy.caps["entity"]["e1"], 1)


if __name__ == "__main__":
    unittest.main()
