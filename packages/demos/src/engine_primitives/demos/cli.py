import argparse,json
from dataclasses import asdict
from datetime import date
from importlib.resources import files
from pathlib import Path
from engine_primitives.core import Provenance,MethodologyProfile
from engine_primitives.evidence import Observation,synthesize
from engine_primitives.temporal import TemporalSignal,build_series,detect_episodes
from engine_primitives.criteria import Candidate,Criterion,rank
from engine_primitives.governance import ClaimPolicy,evaluate_claim
from engine_primitives.composition import SemanticUnit,plan_narrative,realize
from engine_primitives.agent import AgentState,AgentEvent,apply_event,save_state,load_state
from engine_primitives.relations import cyclic_distance,relation_matches,connected_components

def fixture(name):
    return json.loads((files("engine_primitives.demos")/"fixtures"/(name+".json")).read_text(encoding="utf-8"))

def provenance(record_id,method_id):
    return Provenance("synthetic_fixture",method_id,"1.0",record_id)

def evidence_demo():
    data=fixture("evidence")
    rows=[Observation(x["id"],data["claim_id"],x["group"],x["polarity"],x["intensity"],x["confidence"],x["relevance"],provenance(x["id"],"sensor_v1")) for x in data["observations"]]
    return synthesize(rows,data["claim_id"])

def governance_demo():
    data=fixture("governance")
    profile=MethodologyProfile(data["profile_name"],data["profile_version"],{})
    policy=ClaimPolicy(profile,data["minimum_independent_support"],data["minimum_support_confidence"],data["maximum_opposition_intensity"])
    ev=evidence_demo()
    return evaluate_claim(ev,ev.claim_id,policy)

def temporal_demo():
    data=fixture("temporal")
    rows=[TemporalSignal(x["id"],date.fromisoformat(x["start"]),date.fromisoformat(x["end"]),x["role"],x["intensity"],x["confidence"],provenance(x["id"],"temporal_v1")) for x in data["signals"]]
    series=build_series(rows,date.fromisoformat(data["start"]),date.fromisoformat(data["end"]),data["smooth_width"],data["baseline_width"])
    episodes=detect_episodes(series,data["enter"],data["exit"])
    return {"series":series,"episodes":episodes}

def criteria_demo():
    data=fixture("criteria")
    rules=[Criterion(**x) for x in data["criteria"]]
    rows=[Candidate(x["id"],x["metrics"],provenance(x["id"],"criteria_v1")) for x in data["candidates"]]
    return rank(rows,rules)

def narrative_demo():
    data=fixture("narrative")
    units=[SemanticUnit(x["id"],x["claim_id"],x["priority"],tuple(x["variants"])) for x in data["units"]]
    gate=governance_demo()
    plan=plan_narrative(units,{gate.claim_id:gate},data["seed"])
    return {"plan":plan,"text":realize(plan,units)}

def agent_demo(state_file=None):
    data=fixture("agent")
    p=Path(state_file) if state_file else None
    state=load_state(p) if p and p.exists() else AgentState(data["agent_id"],data["initial_level"],"REST",(),data["profile_version"])
    for x in data["events"]:
        state=apply_event(state,AgentEvent(x["id"],x["delta"],provenance(x["id"],"agent_v1")))
    if p:save_state(state,p)
    return state

def relations_demo():
    d=fixture("relations")
    return {"distance":cyclic_distance(d["a"],d["b"],d["period"]),
            "match":relation_matches(d["a"],d["b"],d["period"],d["target"],d["tolerance"]),
            "components":connected_components(d["nodes"],[tuple(x) for x in d["edges"]])}

DEMOS={"evidence":evidence_demo,"temporal":temporal_demo,"criteria":criteria_demo,
       "narrative":narrative_demo,"governance":governance_demo,"relations":relations_demo}

def main(argv=None):
    parser=argparse.ArgumentParser(description="Local synthetic engine demonstrations")
    parser.add_argument("demo",choices=tuple(DEMOS)+("agent","all"))
    parser.add_argument("--state-file",help="Explicit local path for persistent synthetic agent state")
    args=parser.parse_args(argv)
    if args.demo=="agent":
        if not args.state_file:parser.error("agent demo requires --state-file")
        result=agent_demo(args.state_file)
    elif args.demo=="all":
        if not args.state_file:parser.error("all demos require --state-file")
        result={name:fn() for name,fn in DEMOS.items()}
        result["agent"]=agent_demo(args.state_file)
    else:result=DEMOS[args.demo]()
    print(json.dumps(result,default=lambda x:asdict(x) if hasattr(x,"__dataclass_fields__") else str(x),indent=2,sort_keys=True))
    return 0

if __name__=="__main__":raise SystemExit(main())
