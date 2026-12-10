"""Target-behavior tests for Directive 007 foundational contracts."""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from engine_primitives.agent import (AgentEvent, AgentState, EventConflictError,
                                     StateMigrationError, apply_event, load_state, save_state)
from engine_primitives.core import (CanonicalEvent, MethodologyProfile, Provenance,
                                    RecordConflictError, RecordValue, TimeInterval,
                                    ValidationError, ValueState, reconcile_events)
from engine_primitives.evidence import (EvidenceRecord, Observation, Polarity,
                                        reconcile_evidence, shared_origin_components,
                                        synthesize, to_observation)
from engine_primitives.governance import ClaimPolicy, evaluate_claim
from engine_primitives.relations import (DirectedEdge, DirectedGraph, DirectedNode,
                                         GraphConflictError, GraphCycleError, connected_components)
from engine_primitives.rules import (Predicate, Rule, RuleConflictError, RuleTable)


T = datetime(2026, 1, 1, tzinfo=timezone.utc)
I = TimeInterval(T, T + timedelta(hours=1))
P = Provenance("synthetic-source", "synthetic-method", "1", "a")


class P0RegressionTests(unittest.TestCase):
    def test_zero_relevance_mixed_opposition_and_missing(self):
        rows = [Observation("z", "c", "g0", 1, 1, 1, 0, P),
                Observation("a", "c", "g1", 1, .8, .9, 1, P),
                Observation("b", "c", "g2", -1, .5, .8, 1, P)]
        result = synthesize(rows, "c")
        self.assertEqual(result.support_groups, ("g1",))
        self.assertEqual(result.opposition_groups, ("g2",))
        self.assertIn("z", result.selected_ids)
        self.assertNotIn("z", result.supporting_ids)
        policy = ClaimPolicy(MethodologyProfile("m", "1"), 2, 0, 1)
        decision = evaluate_claim(result, "c", policy)
        self.assertFalse(decision.allowed)
        self.assertIn("insufficient_independent_support", decision.reasons)
        self.assertEqual(evaluate_claim(None, "c", policy).reasons, ("missing_evidence",))
        with self.assertRaises(ValidationError):
            Observation("n", "c", "g", 1, float("nan"), 1, 1, P)
        with self.assertRaises(ValidationError):
            Observation("n", "c", "g", 1, 1, float("inf"), 1, P)

    def test_nested_profile_snapshot_fingerprint_and_schema(self):
        values = {"x": [{"threshold": .2}], "enabled": True}
        profile = MethodologyProfile("analysis", "2", values)
        fingerprint = profile.fingerprint
        values["x"][0]["threshold"] = .9
        self.assertEqual(profile.parameters["x"][0]["threshold"], .2)
        with self.assertRaises(TypeError):
            profile.parameters["x"][0]["threshold"] = .8
        self.assertEqual(profile.fingerprint, fingerprint)
        self.assertEqual(MethodologyProfile.from_dict(profile.to_dict()).fingerprint, fingerprint)
        self.assertEqual(profile.identity, "analysis@2")
        with self.assertRaises(ValidationError):
            MethodologyProfile("m", "1", {"bad": float("nan")})
        cycle = []
        cycle.append(cycle)
        with self.assertRaises(ValidationError):
            MethodologyProfile("m", "1", {"cycle": cycle})

    def test_conflicting_event_replay_after_save_load(self):
        state = apply_event(AgentState("agent", .1, "REST", (), "1"), AgentEvent("one", .3, P))
        self.assertIs(apply_event(state, AgentEvent("one", .3, P)), state)
        with self.assertRaises(EventConflictError):
            apply_event(state, AgentEvent("one", -.3, P))
        with TemporaryDirectory() as folder:
            path = Path(folder) / "state.json"
            save_state(state, path)
            loaded = load_state(path)
            self.assertEqual(loaded, state)
            with self.assertRaises(EventConflictError):
                apply_event(loaded, AgentEvent("one", -.3, P))
            data = json.loads(path.read_text())
            del data["event_fingerprints"]
            path.write_text(json.dumps(data))
            with self.assertRaises(StateMigrationError):
                load_state(path)
        with self.assertRaises(ValidationError):
            AgentEvent("bad", float("inf"), P)


class CanonicalRecordTests(unittest.TestCase):
    def test_value_distinctions_and_timezone(self):
        for state in (ValueState.MISSING, ValueState.UNAVAILABLE, ValueState.NEUTRAL):
            self.assertIsNone(RecordValue(state).value)
        self.assertEqual(RecordValue(ValueState.PRESENT, 0).value, 0)
        with self.assertRaises(ValidationError):
            RecordValue(ValueState.MISSING, 0)
        with self.assertRaises(ValidationError):
            TimeInterval(datetime(2026, 1, 1), T)
        with self.assertRaises(ValidationError):
            TimeInterval(T + timedelta(days=1), T)
        self.assertEqual(TimeInterval(T.astimezone(timezone(timedelta(hours=-6))), T).start, T)
        self.assertTrue(I.contains(I.end))
        self.assertTrue(I.overlaps(TimeInterval(I.end, I.end)))
        self.assertFalse(I.overlaps(TimeInterval(I.end + timedelta(seconds=1), I.end + timedelta(seconds=2))))

    def test_event_identity_conflict_supersession_and_round_trip(self):
        a = CanonicalEvent("a", I, P, RecordValue(ValueState.PRESENT, {"n": 0}), upstream_source_ids=("src",))
        same_content_new_id = CanonicalEvent("x", I, Provenance(P.source_id, P.method_id, P.method_version, "x"),
                                             RecordValue(ValueState.PRESENT, {"n": 0}), upstream_source_ids=("src",))
        self.assertEqual(a.content_identity, same_content_new_id.content_identity)
        self.assertNotEqual(a.fingerprint, same_content_new_id.fingerprint)
        self.assertEqual(P.record_id, "a")
        self.assertEqual(CanonicalEvent.from_dict(json.loads(a.to_json())).fingerprint, a.fingerprint)
        self.assertEqual(reconcile_events([a, a]), (a,))
        with self.assertRaises(RecordConflictError):
            reconcile_events([a, CanonicalEvent("a", I, P, RecordValue(ValueState.PRESENT, {"n": 1}))])
        b = CanonicalEvent("b", I, Provenance("s", "m", "1", "b"), RecordValue(ValueState.NEUTRAL), supersedes_id="a")
        self.assertEqual(len(reconcile_events([a, b])), 2)
        with self.assertRaises(ValidationError):
            reconcile_events([b])
        c = CanonicalEvent("c", I, Provenance("s", "m", "1", "c"), RecordValue(ValueState.NEUTRAL), supersedes_id="d")
        d = CanonicalEvent("d", I, Provenance("s", "m", "1", "d"), RecordValue(ValueState.NEUTRAL), supersedes_id="c")
        with self.assertRaises(ValidationError):
            reconcile_events([c, d])

    def test_evidence_contract_and_explicit_independence(self):
        a = EvidenceRecord("a", "c", I, P, RecordValue(ValueState.PRESENT, 0),
                           Polarity.SUPPORT, 0, 1, .7, upstream_source_ids=("upstream",))
        self.assertEqual(EvidenceRecord.from_dict(json.loads(a.to_json())).fingerprint, a.fingerprint)
        equivalent = EvidenceRecord("x", "c", I, Provenance(P.source_id, P.method_id, P.method_version, "x"),
                                    RecordValue(ValueState.PRESENT, 0), Polarity.SUPPORT, 0, 1, .7,
                                    upstream_source_ids=("upstream",))
        self.assertEqual(equivalent.content_identity, a.content_identity)
        self.assertEqual(reconcile_evidence([a, a]), (a,))
        self.assertEqual(to_observation(a, "caller-proven-group").independence_group, "caller-proven-group")
        self.assertEqual(synthesize((to_observation(a, "caller-proven-group"),), "c").support_groups, ())
        with self.assertRaises(ValidationError):
            to_observation(a, "")
        with self.assertRaises(RecordConflictError):
            reconcile_evidence([a, EvidenceRecord("a", "c", I, P, RecordValue(ValueState.PRESENT, 1),
                                                   Polarity.SUPPORT, 1, 1, .7)])
        missing = EvidenceRecord("missing", "c", I, Provenance("s", "m", "1", "missing"),
                                 RecordValue(ValueState.MISSING), Polarity.NEUTRAL, None, None, None)
        with self.assertRaises(ValidationError):
            to_observation(missing, "g")
        with self.assertRaises(ValidationError):
            EvidenceRecord("a", "c", I, P, RecordValue(ValueState.PRESENT, 1),
                           Polarity.SUPPORT, float("nan"), 1, 1)
        first = EvidenceRecord("p", "c", I, Provenance("s", "m", "1", "p"),
                               RecordValue(ValueState.NEUTRAL), Polarity.NEUTRAL, None, None, None,
                               supersedes_id="q")
        second = EvidenceRecord("q", "c", I, Provenance("s", "m", "1", "q"),
                                RecordValue(ValueState.NEUTRAL), Polarity.NEUTRAL, None, None, None,
                                supersedes_id="p")
        with self.assertRaises(ValidationError):
            reconcile_evidence([first, second])


class DirectedGraphTests(unittest.TestCase):
    def graph(self, edges):
        return DirectedGraph((DirectedNode(x) for x in "abc"), edges)

    def test_direction_topology_serialization_and_undirected_separation(self):
        graph = self.graph((DirectedEdge("ab", "a", "b", "depends", P),
                            DirectedEdge("bc", "b", "c", "depends", P)))
        self.assertEqual(graph.reachable("a", "depends"), ("b", "c"))
        self.assertEqual(graph.reachable("c"), ())
        self.assertEqual(graph.incoming("b")[0].edge_id, "ab")
        self.assertEqual(graph.outgoing("b")[0].edge_id, "bc")
        self.assertEqual(graph.dependency_order("depends"), ("a", "b", "c"))
        self.assertEqual(graph.cycles(), ())
        self.assertEqual(DirectedGraph.from_dict(json.loads(graph.to_json())).to_json(), graph.to_json())
        reversed_graph = DirectedGraph(tuple(reversed(graph.nodes)), tuple(reversed(graph.edges)))
        self.assertEqual(reversed_graph.to_json(), graph.to_json())
        self.assertTrue(callable(connected_components))

    def test_cycles_disconnected_conflicts_and_missing_nodes(self):
        edge = DirectedEdge("ab", "a", "b", "depends", P)
        graph = self.graph((edge, DirectedEdge("ba", "b", "a", "depends", P)))
        self.assertEqual(graph.cycles(), (("a", "b"),))
        with self.assertRaises(GraphCycleError):
            graph.dependency_order("depends")
        self.assertEqual(graph.reachable("c"), ())
        with self.assertRaises(GraphConflictError):
            self.graph((edge, edge))
        with self.assertRaises(GraphConflictError):
            self.graph((edge, DirectedEdge("ab", "b", "a", "correlates", P)))
        with self.assertRaises(ValidationError):
            self.graph((DirectedEdge("ad", "a", "d", "depends", P),))
        placeholder = DirectedGraph((DirectedNode("a"),), (DirectedEdge("ad", "a", "d", "depends", P),), missing_node_policy="placeholder")
        self.assertTrue(placeholder.nodes[1].placeholder)
        self.assertEqual(len(DirectedGraph((DirectedNode("a"), DirectedNode("b")), (edge, edge), duplicate_policy="collapse_identical").edges), 1)

    def test_shared_origin_does_not_claim_independence(self):
        graph = self.graph((DirectedEdge("1", "a", "b", "shared_origin", P),
                            DirectedEdge("2", "b", "c", "correlates", P)))
        self.assertEqual(shared_origin_components(graph, ("a", "b", "c")), (("a", "b"), ("c",)))

    def test_contradictory_edge_types_remain_separate(self):
        graph = self.graph((DirectedEdge("supports", "a", "b", "supports", P),
                            DirectedEdge("opposes", "a", "b", "opposes", P)))
        self.assertEqual(len(graph.outgoing("a")), 2)
        self.assertEqual(tuple(edge.edge_type for edge in graph.outgoing("a", "supports")), ("supports",))
        self.assertEqual(tuple(edge.edge_type for edge in graph.outgoing("a", "opposes")), ("opposes",))
        parallel = self.graph((DirectedEdge("first", "a", "b", "supports", P),
                               DirectedEdge("second", "a", "b", "supports", P)))
        self.assertEqual(len(parallel.outgoing("a", "supports")), 2)


class RuleTests(unittest.TestCase):
    def test_context_activation_unknown_and_trace(self):
        rule = Rule("r", "inspect", 3, .4,
                    (Predicate("context", "mode", "eq", "live"),),
                    (Predicate("feature", "load", "ge", .5),))
        table = RuleTable("load-policy", "1", (rule,))
        result = table.evaluate({"load": .8}, {"mode": "live"})
        self.assertEqual(result.selected_label, "inspect")
        self.assertEqual(result.scores, (("inspect", .4),))
        self.assertEqual(result.raw_scores, (("inspect", .4),))
        self.assertEqual(result.trace[0].contribution, .4)
        self.assertEqual(result.matched_ids, ("r",))
        self.assertEqual(table.evaluate({"load": .8}, {}).withheld_ids, ("r",))
        self.assertEqual(table.evaluate({"load": .1}, {"mode": "live"}).unmatched_ids, ("r",))
        self.assertEqual(RuleTable.from_dict(json.loads(table.to_json())).fingerprint, table.fingerprint)
        with self.assertRaises(ValidationError):
            RuleTable("p", "1", (rule,), unknown_policy="reject").evaluate({"load": .8}, {})
        self.assertEqual(RuleTable("p", "1", (rule,), unknown_policy="unmatched").evaluate({"load": .8}, {}).unmatched_ids, ("r",))
        with self.assertRaises(ValidationError):
            table.evaluate({"load": float("inf")}, {"mode": "live"})

    def test_conflict_priority_tie_and_bounds(self):
        rules = (Rule("a", "alpha", 2, .6), Rule("b", "beta", 1, .6))
        self.assertEqual(RuleTable("p", "1", rules).fingerprint,
                         RuleTable("p", "1", tuple(reversed(rules))).fingerprint)
        with self.assertRaises(RuleConflictError):
            RuleTable("p", "1", rules).evaluate({}, {})
        self.assertEqual(RuleTable("p", "1", rules, conflict_policy="priority").evaluate({}, {}).selected_label, "alpha")
        self.assertEqual(RuleTable("p", "1", rules, conflict_policy="tie_order", tie_order=("beta", "alpha")).evaluate({}, {}).selected_label, "beta")
        score = RuleTable("p", "1", (Rule("r", "alpha", 1, 2),)).evaluate({}, {})
        self.assertEqual(score.scores, (("alpha", 1.0),))
        with self.assertRaises(RuleConflictError):
            RuleTable("p", "1", (rules[0], rules[0]))
        with self.assertRaises(ValidationError):
            Predicate("feature", "x", "eval", "x+1")
        with self.assertRaises(ValidationError):
            RuleTable("p", "1", (Rule("a", "alpha", 1, 1e308), Rule("b", "alpha", 1, 1e308))).evaluate({}, {})

    def test_eligibility_and_applicability_are_distinct(self):
        rule = Rule("r", "review", 1, .5,
                    eligibility=(Predicate("feature", "authorized", "eq", True),),
                    applicability=(Predicate("context", "phase", "eq", "active"),))
        table = RuleTable("policy", "1", (rule,))
        ineligible = table.evaluate({"authorized": False}, {"phase": "active"})
        self.assertEqual(ineligible.withheld_ids, ("r",))
        self.assertEqual(ineligible.trace[0].reason, "eligibility_false")
        inactive = table.evaluate({"authorized": True}, {"phase": "idle"})
        self.assertEqual(inactive.unmatched_ids, ("r",))
        self.assertEqual(inactive.trace[0].reason, "applicability_false")
        self.assertEqual(table.evaluate({"authorized": True}, {"phase": "active"}).matched_ids, ("r",))


if __name__ == "__main__":
    unittest.main()
