from dataclasses import dataclass,asdict
from pathlib import Path
import json,os,tempfile
from engine_primitives.core import Provenance, ValidationError, nonempty, unit_interval

@dataclass(frozen=True)
class AgentState:
    agent_id: str
    level: float
    mode: str
    event_ids: tuple[str,...]
    profile_version: str
    event_provenance: tuple[Provenance,...] = ()
    def __post_init__(self):
        nonempty(self.agent_id,"agent_id");nonempty(self.profile_version,"profile_version")
        unit_interval(self.level,"level")
        if self.mode not in ("REST","ACTIVE"):raise ValidationError("invalid mode")
        if len(set(self.event_ids))!=len(self.event_ids):raise ValidationError("duplicate event ID")
        if len(self.event_ids)!=len(self.event_provenance):raise ValidationError("event provenance length mismatch")
        if any(not isinstance(p,Provenance) for p in self.event_provenance):raise ValidationError("invalid event provenance")

@dataclass(frozen=True)
class AgentEvent:
    event_id: str
    delta: float
    provenance: Provenance
    def __post_init__(self):
        nonempty(self.event_id,"event_id")
        if isinstance(self.delta,bool) or not isinstance(self.delta,(int,float)) or not -1<=self.delta<=1:
            raise ValidationError("delta must be in [-1,1]")
        if not isinstance(self.provenance,Provenance):raise ValidationError("provenance required")

def apply_event(state: AgentState,event: AgentEvent,enter: float=0.65,exit: float=0.35) -> AgentState:
    if not 0<=exit<enter<=1:raise ValidationError("invalid hysteresis thresholds")
    if event.event_id in state.event_ids:return state
    value=min(1.0,max(0.0,state.level+event.delta))
    mode=state.mode
    if mode=="REST" and value>=enter:mode="ACTIVE"
    elif mode=="ACTIVE" and value<=exit:mode="REST"
    return AgentState(state.agent_id,value,mode,state.event_ids+(event.event_id,),state.profile_version,state.event_provenance+(event.provenance,))

def save_state(state: AgentState,path: str|Path) -> None:
    target=Path(path);target.parent.mkdir(parents=True,exist_ok=True)
    payload=json.dumps(asdict(state),sort_keys=True,separators=(",",":"))
    fd,temp=tempfile.mkstemp(prefix=".agent-",dir=target.parent)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as stream:
            stream.write(payload);stream.flush();os.fsync(stream.fileno())
        os.replace(temp,target)
    finally:
        if os.path.exists(temp):os.unlink(temp)

def load_state(path: str|Path) -> AgentState:
    p=Path(path)
    try:data=json.loads(p.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError) as e:raise ValidationError("cannot load state: "+str(e)) from e
    try:return AgentState(data["agent_id"],data["level"],data["mode"],tuple(data["event_ids"]),data["profile_version"],tuple(Provenance(**x) for x in data["event_provenance"]))
    except (KeyError,TypeError) as e:raise ValidationError("invalid state schema") from e
