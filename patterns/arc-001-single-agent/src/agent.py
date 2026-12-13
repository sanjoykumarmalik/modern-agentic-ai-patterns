"""One replaceable selector. Offline replay only."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
TOOLS=("subscription","shipment","incident")
VALID={"subscription":{"active","expired"},"shipment":{"pending","delivered"},
       "incident":{"open","clear"}}


def verdict(e):
    if e.get("subscription")=="expired":
        return "renewal_review"
    if e.get("subscription")=="active":
        if e.get("shipment")=="pending":
            return "delivery_review"
        if e.get("shipment")=="delivered":
            if e.get("incident")=="open":
                return "known_incident"
            if e.get("incident")=="clear":
                return "technical_review"
    return None


def next_read(order,view):
    return next(({"read":t} for t in order if t in view["available"]),{"stop":True})


def replay(view):
    order=("incident","subscription","shipment") if view["topic"]=="outage" else TOOLS
    return next_read(order,view)


def fixed(view):
    return next_read(TOOLS,view)


def run(case, selector=replay, limit=3, cancelled=lambda:False):
    if type(limit) is not int or not 1<=limit<=3:
        raise ValueError("invalid limit")
    seen, trace, calls = {}, [], 0

    def finish(code):
        return dict(code=code,calls=calls,trace=trace)

    while calls<limit:
        if cancelled():
            return finish("cancelled")
        calls+=1
        available=tuple(t for t in TOOLS if t not in seen and t in case["grants"])
        action=selector({"topic":case["topic"],"seen":dict(seen),"available":available})
        if isinstance(action,dict) and set(action)=={"stop"} and action["stop"] is True:
            return finish("review")
        if not isinstance(action,dict) or set(action)!={"read"} or action["read"] not in available:
            return finish("blocked")
        tool=action["read"]
        if cancelled():
            return finish("cancelled")
        trace.append(tool)
        reply=case["records"].get(tool)
        if not isinstance(reply,dict) or reply.get("case")!=case["id"]:
            return finish("unverified")
        status=reply.get("status")
        if not isinstance(status,str) or status not in VALID[tool]:
            return finish("unverified")
        seen[tool]=status
        result=verdict(seen)
        if result:
            return finish(result)
    return finish("budget")


def cases():
    return json.loads((ROOT/"examples/cases.json").read_text())


if __name__=="__main__":
    for case in cases():
        for selector in (fixed,replay):
            print(case["id"],selector.__name__,json.dumps(run(case,selector)))
