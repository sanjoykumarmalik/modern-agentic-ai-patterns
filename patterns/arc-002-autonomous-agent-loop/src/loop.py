"""Deterministic replay of a bounded investigation. One logical service scope."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
TOOLS=("metrics","changes","dependencies","logs")
FACTS={"metrics":{"errors","normal"},"changes":{"release","none"},
       "dependencies":{"slow","healthy"},"logs":{"upstream_timeout","internal_error"}}


def propose(view):
    evidence=view["evidence"]
    if "metrics" not in evidence:
        return {"read":"metrics"}
    if "logs" not in evidence:
        return {"read":"logs"}
    return {"read":"dependencies" if evidence["logs"]=="upstream_timeout" else "changes"}


def verify(e):
    if e.get("metrics")!="errors":
        return None
    if e.get("logs")=="upstream_timeout" and e.get("dependencies")=="slow":
        return "dependency_lead"
    if e.get("logs")=="internal_error" and e.get("changes")=="release":
        return "change_lead"
    return None


def run(case,selector=propose,steps=4,tokens=400,cents=4,deadline=800,cancel=lambda:False):
    if any(type(v) is not int or v<0 for v in (steps,tokens,cents,deadline)):
        raise ValueError("invalid allowance")
    evidence,seen,trace={},set(),[]
    elapsed=stale=used=0

    def finish(reason):
        return dict(reason=reason,decisions=used,elapsed_ms=elapsed,trace=trace)

    while True:
        if cancel():
            return finish("cancelled")
        if elapsed>=deadline:
            return finish("deadline")
        if used>=steps:
            return finish("steps")
        if tokens<100 or cents<1:
            return finish("inference_budget")
        used+=1
        tokens-=100
        cents-=1
        action=selector(dict(evidence=dict(evidence),remaining=steps-used))
        elapsed+=80
        if cancel():
            return finish("cancelled")
        if elapsed>=deadline:
            return finish("deadline")
        if isinstance(action,dict) and set(action)=={"stop"} and action["stop"] is True:
            return finish("review")
        if not isinstance(action,dict) or set(action)!={"read"} or action["read"] not in TOOLS:
            return finish("denied")
        tool=action["read"]
        key=(tool,tuple(sorted(evidence.items())))
        if key in seen:
            return finish("cycle")
        seen.add(key)
        trace.append(tool)
        elapsed+=100
        if elapsed>=deadline:
            return finish("deadline")
        if cancel():
            return finish("cancelled")
        result=case["results"].get(tool)
        if result is None:
            stale+=1
        elif not isinstance(result,str) or result not in FACTS[tool]:
            return finish("invalid")
        elif tool in evidence:
            stale+=1
        else:
            evidence[tool]=result
            stale=0
        lead=verify(evidence)
        if lead:
            return finish(lead)
        if stale>=2:
            return finish("no_progress")


def cases():
    return json.loads((ROOT/"examples/cases.json").read_text())


def fixed(view):
    return next(({"read":t} for t in TOOLS if t not in view["evidence"]),{"stop":True})


if __name__=="__main__":
    for c in cases():
        for policy in (fixed,propose):
            print(c["id"],policy.__name__,json.dumps(run(c,policy)))
