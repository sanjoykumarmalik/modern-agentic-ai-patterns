"""Observable ReAct interface replay. No model calls or private traces."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def policy(view):
    if "asset" not in view:
        return {"action":"asset"}
    item=view["asset"]
    if "terms" not in view:
        return {"action":"terms","ref":item["contract"]}
    if view["terms"]["basis"]=="meter" and "meter" not in view:
        return {"action":"meter","ref":item["serial"]}
    return {"action":"finish"}


def allowed(e):
    if "asset" not in e:
        return [{"action":"asset"}]
    if "terms" not in e:
        return [{"action":"terms","ref":e["asset"]["contract"]}]
    if e["terms"]["basis"]=="meter" and "meter" not in e:
        return [{"action":"meter","ref":e["asset"]["serial"]}]
    return [{"action":"finish"}]


def validate(op,r,e):
    if not isinstance(r,dict):
        return None
    if op=="asset" and r.get("case")=="C9":
        keys=("serial","contract")
        if all(isinstance(r.get(k),str) and r[k] for k in keys):
            return {k:r[k] for k in keys}
    if op=="terms" and r.get("ref")==e["asset"]["contract"]:
        if r.get("basis")=="calendar" and type(r.get("active")) is bool:
            return dict(basis="calendar",active=r["active"])
        if r.get("basis")=="meter" and type(r.get("limit")) is int and r["limit"]>0:
            return dict(basis="meter",limit=r["limit"])
    if (op=="meter" and r.get("ref")==e["asset"]["serial"] and r.get("fresh") is True
            and type(r.get("hours")) is int and r["hours"]>=0):
        return dict(hours=r["hours"])
    return None


def run(case,actor=policy,limit=4):
    if type(limit) is not int or not 1<=limit<=4:
        raise ValueError("invalid limit")
    evidence={}
    trace=[]
    for i in range(limit):
        proposal=actor({k:dict(v) for k,v in evidence.items()})
        if proposal=={"action":"review"}:
            return "review",trace
        if proposal not in allowed(evidence):
            return "blocked",trace
        op=proposal["action"]
        if op=="finish":
            terms=evidence["terms"]
            ok=(terms["active"] if terms["basis"]=="calendar" else
                evidence["meter"]["hours"]<=terms["limit"])
            return ("within" if ok else "outside"),trace
        obs=validate(op,case.get(op),evidence)
        trace.append({"proposal":proposal,"observation":obs})
        if obs is None:
            return "unverified",trace
        evidence[op]=obs
    return "limit",trace


def cases():
    return json.loads((ROOT/"examples/cases.json").read_text())


if __name__=="__main__":
    for name,c in cases().items():
        result,trace=run(c)
        print(name,result,json.dumps(trace))
