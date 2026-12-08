from dataclasses import dataclass
from math import isfinite
from datetime import date,timedelta
from typing import Iterable
from engine_primitives.core import Provenance, ValidationError, nonempty, unit_interval

@dataclass(frozen=True)
class TemporalSignal:
    signal_id: str
    start: date
    end: date
    role: str
    intensity: float
    confidence: float
    provenance: Provenance
    def __post_init__(self):
        nonempty(self.signal_id,"signal_id")
        if type(self.start) is not date or type(self.end) is not date or self.end<self.start:
            raise ValidationError("invalid signal interval")
        if self.role not in ("structural","trigger"):
            raise ValidationError("role must be structural or trigger")
        unit_interval(self.intensity,"intensity");unit_interval(self.confidence,"confidence")
        if not isinstance(self.provenance,Provenance):raise ValidationError("provenance required")

@dataclass(frozen=True)
class DayState:
    day: date
    raw: float
    structural: float
    trigger: float
    smooth: float
    baseline: float
    residual: float
    contributor_ids: tuple[str,...]
    contributor_confidence: tuple[float,...]
    contributor_provenance: tuple[Provenance,...]

@dataclass(frozen=True)
class Episode:
    start: date
    end: date
    peak_day: date
    peak_residual: float
    contributor_ids: tuple[str,...]
    state_path: tuple[str,...]

def _mean_window(values,center,width):
    radius=width//2
    a=max(0,center-radius);b=min(len(values),center+radius+1)
    return sum(values[a:b])/(b-a)

def build_series(signals: Iterable[TemporalSignal], start: date, end: date,
                 smooth_width: int=7, baseline_width: int=35) -> tuple[DayState,...]:
    if type(start) is not date or type(end) is not date or end<start:
        raise ValidationError("invalid timeline")
    if any(isinstance(w,bool) or not isinstance(w,int) for w in (smooth_width,baseline_width)) or smooth_width<1 or baseline_width<1 or smooth_width%2!=1 or baseline_width%2!=1 or baseline_width<smooth_width:
        raise ValidationError("widths must be positive odd and baseline >= smooth")
    rows=list(signals)
    if any(not isinstance(s,TemporalSignal) for s in rows):raise ValidationError("invalid signal")
    if len({s.signal_id for s in rows})!=len(rows):raise ValidationError("duplicate signal ID")
    days=[start+timedelta(days=i) for i in range((end-start).days+1)]
    raw=[];structural=[];trigger=[];contributors=[]
    for day in days:
        active=sorted((s for s in rows if s.start<=day<=s.end),key=lambda s:s.signal_id)
        st=sum(s.intensity for s in active if s.role=="structural")
        tr=sum(s.intensity for s in active if s.role=="trigger")
        structural.append(st);trigger.append(tr);raw.append(st+tr)
        contributors.append(active)
    smooth=[_mean_window(raw,i,smooth_width) for i in range(len(days))]
    baseline=[_mean_window(raw,i,baseline_width) for i in range(len(days))]
    return tuple(DayState(day,raw[i],structural[i],trigger[i],smooth[i],baseline[i],smooth[i]-baseline[i],
        tuple(s.signal_id for s in contributors[i]),tuple(s.confidence for s in contributors[i]),tuple(s.provenance for s in contributors[i])) for i,day in enumerate(days))

def detect_episodes(series: Iterable[DayState], enter: float, exit: float,
                    max_gap_days: int=0) -> tuple[Episode,...]:
    rows=list(series)
    if any(isinstance(v,bool) or not isinstance(v,(int,float)) or not isfinite(v) for v in (enter,exit)) or isinstance(max_gap_days,bool) or not isinstance(max_gap_days,int) or enter<=0 or exit<0 or exit>=enter or max_gap_days<0:
        raise ValidationError("require 0 <= exit < enter and nonnegative gap")
    if not rows:return ()
    if any(rows[i].day!=rows[i-1].day+timedelta(days=1) for i in range(1,len(rows))):
        raise ValidationError("series must be contiguous and sorted")
    result=[];active=[];gap=0
    def finish(active):
        while active and active[-1].residual<exit:active.pop()
        if not active:return
        peak=max(active,key=lambda x:(x.residual,-x.day.toordinal()))
        ids=tuple(sorted({v for x in active for v in x.contributor_ids}))
        states=tuple("PEAK" if x.day==peak.day else "ACTIVE" if x.residual>=exit else "GAP" for x in active)
        result.append(Episode(active[0].day,active[-1].day,peak.day,peak.residual,ids,states))
    for x in rows:
        if not active:
            if x.residual>=enter:active=[x];gap=0
            continue
        if x.residual>=exit:
            active.append(x);gap=0
        elif gap<max_gap_days:
            active.append(x);gap+=1
        else:
            finish(active);active=[];gap=0
            if x.residual>=enter:active=[x]
    if active:finish(active)
    return tuple(result)
