"""Correlate existing observations; never dispatch or retry jobs."""
import argparse,json,math,time
from pathlib import Path
def fresh(v,now,limit):
    return type(v) in (int,float) and math.isfinite(v) and 0<=now-v<=limit
def mapping(v):return v if isinstance(v,dict) else {}
def evaluate(report,now,previous=None):
    report=mapping(report);previous=mapping(previous)
    h=mapping(report.get("heartbeat"));t=mapping(report.get("transport"));i=mapping(report.get("integrity"))
    hf=fresh(h.get("at"),now,90);tf=fresh(t.get("at"),now,120)
    channels=[t.get(k) if tf and type(t.get(k)) is bool else None for k in ("lan","overlay")]
    if not all(type(x) is bool for x in channels):state="TRANSPORT_UNKNOWN"
    elif hf and not any(channels):state="HEARTBEAT_TRANSPORT_CONFLICT"
    elif hf and h.get("healthy") is False:state="REPORTED_DEGRADED"
    elif hf and h.get("healthy") is True:state="HEALTHY" if all(channels) else "PARTIAL_TRANSPORT"
    elif hf:state="HEARTBEAT_INVALID"
    elif any(channels):state="TELEMETRY_LOSS"
    else:state="UNREACHABLE_OR_ASLEEP"
    at=t.get("at") if tf else None;count=1
    old=previous.get("sample_at");n=previous.get("distinct_samples")
    if state==previous.get("node_state") and at is not None and type(n) is int and 1<=n<=2:
        if at==old:count=n
        elif fresh(old,now,180) and old<at:count=min(2,n+1)
    integrity="UNKNOWN" if not fresh(i.get("at"),now,240) else "PASS" if i.get("ok") is True else "REVIEW" if i.get("ok") is False else "UNKNOWN"
    return {"node_state":state,"sample_at":at,"distinct_samples":count,"integrity":integrity,
            "status":"NO_CURRENT_ANOMALY" if state=="HEALTHY" and integrity=="PASS" else "REVIEW_REQUIRED",
            "automatic_actions":False,"physical_failure_confirmed":False}
def read(path):
    with open(path,"rb") as f:raw=f.read(1048577)
    if len(raw)>1048576:raise ValueError("input too large")
    obj=json.loads(raw)
    if not isinstance(obj,dict):raise ValueError("expected object")
    return obj
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("report",type=Path);p.add_argument("--previous",type=Path);p.add_argument("--now",type=float)
    a=p.parse_args()
    try:
        now=time.time() if a.now is None else a.now
        if not math.isfinite(now):raise ValueError("clock")
        r=evaluate(read(a.report),now,read(a.previous) if a.previous else None)
    except (OSError,ValueError,TypeError):
        print(json.dumps({"status":"REVIEW_REQUIRED","reason":"INVALID_INPUT","automatic_actions":False}));return 3
    print(json.dumps(r,indent=2));return 0 if r["status"]=="NO_CURRENT_ANOMALY" else 2
if __name__=="__main__":raise SystemExit(main())
