import json,math,tempfile,unittest
from datetime import date,timedelta
from pathlib import Path
from engine_primitives.core import Provenance,MethodologyProfile,ValidationError,unit_interval
from engine_primitives.evidence import Observation,synthesize
from engine_primitives.temporal import TemporalSignal,DayState,build_series,detect_episodes
from engine_primitives.criteria import Candidate,Criterion,rank
from engine_primitives.governance import ClaimPolicy,evaluate_claim
from engine_primitives.composition import SemanticUnit,plan_narrative,realize
from engine_primitives.agent import AgentState,AgentEvent,apply_event,save_state,load_state
from engine_primitives.relations import cyclic_distance,relation_matches,connected_components
from engine_primitives.demos.cli import evidence_demo,temporal_demo,criteria_demo,narrative_demo,agent_demo,governance_demo,relations_demo

WORK=Path(__file__).resolve().parents[1]/"work"
WORK.mkdir(exist_ok=True)
P=Provenance("synthetic","test","1.0","r1")
def obs(i,group,polarity=1,intensity=.7,confidence=.8,relevance=1):
    return Observation(i,"claim",group,polarity,intensity,confidence,relevance,P)

class CoreTests(unittest.TestCase):
    def test_validation(self):
        for x in (float("nan"),float("inf"),-0.1,1.1,True):
            with self.assertRaises(ValidationError):unit_interval(x,"x")
        self.assertEqual(unit_interval(0,"x"),0.0)
        with self.assertRaises(ValidationError):Provenance("","m","1","r")

class EvidenceTests(unittest.TestCase):
    def test_duplicate_and_contradiction_separate(self):
        rows=[obs("a","sensor",1,.8,.9),obs("b","sensor",1,.6,.8),obs("c","operator",-1,.3,.7)]
        result=synthesize(rows,"claim")
        self.assertEqual(result.support_groups,("sensor",))
        self.assertEqual(result.opposition_groups,("operator",))
        self.assertEqual(result.supporting_ids,("a",))
        self.assertEqual(result.opposing_ids,("c",))
        self.assertEqual(result.suppressed_duplicate_ids,("b",))
        self.assertAlmostEqual(result.support_intensity,.8)
        self.assertAlmostEqual(result.opposition_intensity,.3)
        self.assertEqual(result.all_ids,("a","b","c"))
        self.assertEqual(result.observation_provenance,(("a",P),("b",P),("c",P)))
        self.assertEqual(result,synthesize(reversed(rows),"claim"))
    def test_independent_confidence(self):
        r=synthesize([obs("a","one",confidence=.8),obs("b","two",confidence=.5)],"claim")
        self.assertAlmostEqual(r.support_confidence,.9)
        self.assertEqual(len(r.support_groups),2)
    def test_empty_and_bad_id(self):
        r=synthesize([],"claim")
        self.assertEqual(r.support_groups,())
        self.assertEqual(r.support_confidence,0)
        with self.assertRaises(ValidationError):synthesize([obs("x","g"),obs("x","h")],"claim")
        with self.assertRaises(ValidationError):obs("x","g",polarity=0)

class GovernanceTests(unittest.TestCase):
    def setUp(self):
        self.policy=ClaimPolicy(MethodologyProfile("safety","v1"),2,.8,.4)
    def test_allowed_with_conflict_recorded(self):
        ev=synthesize([obs("a","one",confidence=.9),obs("b","two",confidence=.9),obs("c","third",-1,.3,.8)],"claim")
        gate=evaluate_claim(ev,"claim",self.policy)
        self.assertTrue(gate.allowed)
        self.assertEqual(gate.supporting_ids,("a","b"))
        self.assertEqual(ev.opposing_ids,("c",))
        self.assertEqual(gate.profile_version,"v1")
    def test_missing_and_independence(self):
        self.assertEqual(evaluate_claim(None,"claim",self.policy).reasons,("missing_evidence",))
        ev=synthesize([obs("a","same"),obs("b","same")],"claim")
        self.assertIn("insufficient_independent_support",evaluate_claim(ev,"claim",self.policy).reasons)
        review=ClaimPolicy(self.policy.profile,2,.8,.4,"review")
        self.assertEqual(evaluate_claim(None,"claim",review).state,"REVIEW")
    def test_opposition_and_wrong_claim(self):
        ev=synthesize([obs("a","one"),obs("b","two"),obs("c","three",-1,.6)],"claim")
        self.assertIn("material_opposition",evaluate_claim(ev,"claim",self.policy).reasons)
        with self.assertRaises(ValidationError):evaluate_claim(ev,"other",self.policy)

class TemporalTests(unittest.TestCase):
    def test_series_channels_and_provenance(self):
        d=date(2025,1,1)
        rows=[TemporalSignal("base",d,d+timedelta(days=4),"structural",.2,.9,P),
              TemporalSignal("spike",d+timedelta(days=2),d+timedelta(days=2),"trigger",.8,.7,P)]
        s=build_series(rows,d,d+timedelta(days=4),3,5)
        self.assertEqual(len(s),5)
        self.assertAlmostEqual(s[2].raw,1)
        self.assertAlmostEqual(s[2].structural,.2)
        self.assertAlmostEqual(s[2].trigger,.8)
        self.assertEqual(s[2].contributor_ids,("base","spike"))
        self.assertEqual(s[2].contributor_provenance,(P,P))
        self.assertGreater(s[2].residual,0)
    def test_episode_gap_and_contiguity(self):
        d=date(2025,1,1)
        values=[0,.6,.4,.1,.4,0]
        rows=[DayState(d+timedelta(days=i),v,0,v,v,0,v,("x",),(.8,),(P,)) for i,v in enumerate(values)]
        ep=detect_episodes(rows,.5,.2,1)
        self.assertEqual(len(ep),1)
        self.assertEqual(ep[0].start,d+timedelta(days=1))
        self.assertEqual(ep[0].end,d+timedelta(days=4))
        self.assertIn("GAP",ep[0].state_path)
        with self.assertRaises(ValidationError):detect_episodes(rows[:1]+rows[2:],.5,.2)
    def test_invalid_inputs(self):
        d=date(2025,1,1)
        s=TemporalSignal("a",d,d,"trigger",.5,.8,P)
        with self.assertRaises(ValidationError):build_series([s,s],d,d)
        with self.assertRaises(ValidationError):build_series([s],d,d,2,5)
        with self.assertRaises(ValidationError):detect_episodes([],1,1)

class CriteriaTests(unittest.TestCase):
    def setUp(self):
        self.rules=[Criterion("quality",.6),Criterion("cost",.4,"lower")]
        self.rows=[Candidate("a",{"quality":9,"cost":100},P),Candidate("b",{"quality":7,"cost":50},P),Candidate("c",{"quality":5,"cost":120},P)]
    def test_rank_and_pool_trace(self):
        r=rank(self.rows,self.rules)
        self.assertEqual(r[0].candidate_id,"a")
        self.assertEqual(r[0].pool_ids,("a","b","c"))
        self.assertEqual(r[0].raw_metrics["cost"],100)
        self.assertEqual(r[0].provenance,P)
        self.assertEqual(r,rank(reversed(self.rows),self.rules))
        small=rank(self.rows[:2],self.rules)
        self.assertNotEqual(r[0].normalized_metrics["cost"],small[0].normalized_metrics["cost"])
    def test_missing_policy(self):
        bad=Candidate("bad",{"quality":None,"cost":1},P)
        with self.assertRaises(ValidationError):rank(self.rows+[bad],self.rules)
        self.assertEqual(len(rank(self.rows+[bad],self.rules,"skip_candidate")),3)
        with self.assertRaises(ValidationError):rank(self.rows,self.rules,"neutralize")
    def test_tie_determinism(self):
        rows=[Candidate("b",{"quality":1,"cost":1},P),Candidate("a",{"quality":1,"cost":1},P)]
        self.assertEqual([x.candidate_id for x in rank(rows,self.rules)],["a","b"])

class CompositionTests(unittest.TestCase):
    def test_seed_and_claim_gate(self):
        units=[SemanticUnit("u","claim",1,("A","B")),SemanticUnit("x","other",2,("unsupported",))]
        ev=synthesize([obs("a","one"),obs("b","two")],"claim")
        gate=evaluate_claim(ev,"claim",ClaimPolicy(MethodologyProfile("p","1"),2,.8,.1))
        plan=plan_narrative(units,{"claim":gate},42)
        self.assertEqual(plan.withheld_unit_ids,("x",))
        self.assertEqual(realize(plan,units),realize(plan,units))
        self.assertIn(realize(plan,units),("A","B"))
        with self.assertRaises(ValidationError):plan_narrative(units,{"claim":gate},None)

class AgentTests(unittest.TestCase):
    def test_hysteresis_idempotence_and_persistence(self):
        s=AgentState("bot",.2,"REST",(),"1")
        e1=AgentEvent("rise",.5,P)
        s=apply_event(s,e1)
        self.assertEqual(s.mode,"ACTIVE")
        self.assertEqual(apply_event(s,e1),s)
        s=apply_event(s,AgentEvent("small_fall",-.2,P))
        self.assertEqual(s.mode,"ACTIVE")
        s=apply_event(s,AgentEvent("large_fall",-.2,P))
        self.assertEqual(s.mode,"REST")
        with tempfile.TemporaryDirectory(dir=WORK) as td:
            path=Path(td)/"state.json"
            save_state(s,path)
            self.assertEqual(load_state(path),s)
            data=json.loads(path.read_text())
            self.assertEqual(data["event_provenance"][0]["method_id"],"test")
            path.write_text("{}")
            with self.assertRaises(ValidationError):load_state(path)
    def test_bad_threshold(self):
        with self.assertRaises(ValidationError):apply_event(AgentState("bot",0,"REST",(),"1"),AgentEvent("e",.1,P),.2,.2)

class RelationTests(unittest.TestCase):
    def test_wrap_boundary_and_components(self):
        self.assertEqual(cyclic_distance(23.5,.5,24),1)
        self.assertTrue(relation_matches(23.5,.5,24,1,0))
        self.assertEqual(connected_components(["a","b","c"],[("a","b")]),(("a","b"),("c",)))
        with self.assertRaises(ValidationError):connected_components(["a"],[("a","b")])
        with self.assertRaises(ValidationError):cyclic_distance(1,2,0)

class DemoTests(unittest.TestCase):
    def test_synthetic_examples(self):
        self.assertEqual(len(evidence_demo().support_groups),2)
        self.assertTrue(governance_demo().allowed)
        self.assertTrue(temporal_demo()["episodes"])
        self.assertEqual(criteria_demo()[0].candidate_id,"service_gamma")
        self.assertIn("unproven",narrative_demo()["plan"].withheld_unit_ids)
        self.assertTrue(relations_demo()["match"])
        with tempfile.TemporaryDirectory(dir=WORK) as td:
            p=Path(td)/"agent.json"
            state=agent_demo(p)
            self.assertEqual(agent_demo(p),state)

if __name__=="__main__":unittest.main()
