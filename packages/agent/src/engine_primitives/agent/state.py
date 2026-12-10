from dataclasses import dataclass,asdict
from pathlib import Path
from math import isfinite
import json,os,tempfile
from engine_primitives.core import Provenance, ValidationError, content_fingerprint, nonempty, unit_interval

class EventConflictError(ValidationError):
    """A known event ID was replayed with different content."""

class StateMigrationError(ValidationError):
    """Stored state lacks information needed for safe replay."""

@dataclass(frozen=True)
class AgentState:
    agent_id: str
    level: float
    mode: str
    event_ids: tuple[str,...]
    profile_version: str
    event_provenance: tuple[Provenance,...] = ()
    event_fingerprints: tuple[str,...] = ()
    def __post_init__(self):
        nonempty(self.agent_id,"agent_id");nonempty(self.profile_version,"profile_version")
        unit_interval(self.level,"level")
        if self.mode not in ("REST","ACTIVE"):raise ValidationError("invalid mode")
        if len(set(self.event_ids))!=len(self.event_ids):raise ValidationError("duplicate event ID")
        if len(self.event_ids)!=len(self.event_provenance):raise ValidationError("event provenance length mismatch")
        if len(self.event_ids)!=len(self.event_fingerprints):raise ValidationError("event fingerprint length mismatch")
        if any(not isinstance(p,Provenance) for p in self.event_provenance):raise ValidationError("invalid event provenance")
        if any(not isinstance(x,str) or len(x)!=64 for x in self.event_fingerprints):raise ValidationError("invalid event fingerprint")

@dataclass(frozen=True)
class AgentEvent:
    event_id: str
    delta: float
    provenance: Provenance
    def __post_init__(self):
        nonempty(self.event_id,"event_id")
        if isinstance(self.delta,bool) or not isinstance(self.delta,(int,float)) or not isfinite(self.delta) or not -1<=self.delta<=1:
            raise ValidationError("delta must be in [-1,1]")
        if not isinstance(self.provenance,Provenance):raise ValidationError("provenance required")

    @property
    def fingerprint(self) -> str:
        return content_fingerprint({"event_id":self.event_id,"delta":float(self.delta),
                                    "provenance":asdict(self.provenance)})

def apply_event(state: AgentState,event: AgentEvent,enter: float=0.65,exit: float=0.35) -> AgentState:
    if not isinstance(state,AgentState) or not isinstance(event,AgentEvent):raise ValidationError("state and event required")
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not isfinite(x) for x in (enter,exit)) or not 0<=exit<enter<=1:
        raise ValidationError("invalid hysteresis thresholds")
    if event.event_id in state.event_ids:
        index=state.event_ids.index(event.event_id)
        if state.event_fingerprints[index]!=event.fingerprint:
            raise EventConflictError("event ID has conflicting payload: "+event.event_id)
        return state
    value=min(1.0,max(0.0,state.level+event.delta))
    mode=state.mode
    if mode=="REST" and value>=enter:mode="ACTIVE"
    elif mode=="ACTIVE" and value<=exit:mode="REST"
    return AgentState(state.agent_id,value,mode,state.event_ids+(event.event_id,),state.profile_version,
                      state.event_provenance+(event.provenance,),state.event_fingerprints+(event.fingerprint,))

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
    if data.get("event_ids") and "event_fingerprints" not in data:
        raise StateMigrationError("stored event payloads cannot be verified")
    try:return AgentState(data["agent_id"],data["level"],data["mode"],tuple(data["event_ids"]),data["profile_version"],
                          tuple(Provenance(**x) for x in data["event_provenance"]),tuple(data.get("event_fingerprints",())))
    except (KeyError,TypeError) as e:raise ValidationError("invalid state schema") from e
