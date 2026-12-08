from math import isfinite
from typing import Iterable
from engine_primitives.core import ValidationError

def cyclic_distance(a: float,b: float,period: float) -> float:
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not isfinite(x) for x in (a,b,period)) or period<=0:
        raise ValidationError("finite values and positive period required")
    delta=abs((a-b)%period)
    return min(delta,period-delta)

def relation_matches(a: float,b: float,period: float,target: float,tolerance: float) -> bool:
    distance=cyclic_distance(a,b,period)
    if any(isinstance(x,bool) or not isinstance(x,(int,float)) or not isfinite(x) for x in (target,tolerance)) or not 0<=target<=period/2 or not 0<=tolerance<=period/2:
        raise ValidationError("invalid relation target or tolerance")
    return abs(distance-target)<=tolerance

def connected_components(nodes: Iterable[str],edges: Iterable[tuple[str,str]]) -> tuple[tuple[str,...],...]:
    vertices=set(nodes);adj={n:set() for n in vertices}
    for a,b in edges:
        if a not in vertices or b not in vertices:raise ValidationError("edge endpoint missing")
        adj[a].add(b);adj[b].add(a)
    result=[];seen=set()
    for start in sorted(vertices):
        if start in seen:continue
        stack=[start];component=[]
        while stack:
            n=stack.pop()
            if n in seen:continue
            seen.add(n);component.append(n);stack.extend(sorted(adj[n]-seen,reverse=True))
        result.append(tuple(sorted(component)))
    return tuple(result)
