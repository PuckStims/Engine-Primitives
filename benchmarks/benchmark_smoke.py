from __future__ import annotations
from datetime import date,timedelta
from pathlib import Path
from time import perf_counter
import json,sys
ROOT=Path(__file__).resolve().parents[1]
for package in sorted((ROOT/"packages").iterdir()):
    src=package/"src"
    if src.is_dir():sys.path.insert(0,str(src))
from engine_primitives.core import Provenance
from engine_primitives.relations import cyclic_distance
from engine_primitives.temporal import TemporalSignal,build_series

def main():
    start=perf_counter()
    checksum=sum(cyclic_distance(i, i+3, 17) for i in range(50000))
    periodic_seconds=perf_counter()-start
    p=Provenance("synthetic","benchmark","1.0","temporal")
    first=date(2026,1,1)
    signals=[TemporalSignal(str(i),first+timedelta(days=i%200),first+timedelta(days=i%200+4),"trigger" if i%3 else "structural",0.2,0.8,p) for i in range(100)]
    start=perf_counter()
    days=build_series(signals,first,first+timedelta(days=364),7,35)
    temporal_seconds=perf_counter()-start
    print(json.dumps({"periodic_calls":50000,"periodic_checksum":checksum,"periodic_seconds":periodic_seconds,"signals":len(signals),"days":len(days),"temporal_seconds":temporal_seconds},sort_keys=True))

if __name__=="__main__":main()

