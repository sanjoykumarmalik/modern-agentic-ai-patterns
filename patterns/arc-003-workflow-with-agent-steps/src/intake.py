"""Synthetic intake. Routing is simulated. No external side effects."""
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
ROUTES={"invoice":"payables","delivery":"logistics","master":"controlled_review"}
EXPECTED={"invoice":("invoice_ref","match"),"delivery":("order_ref","match")}


def replay(view):
    if view["facts"]:
        source=next(iter(view["facts"]))
        return {"category":"invoice" if source=="invoice_ref" else "delivery"}
    return {"read":"invoice_ref" if "bill" in view["text"] else "order_ref"}


def investigate(case,selector):
    facts={}
    for i in (1,2):
        proposal=selector({"text":case["text"],"facts":dict(facts)})
        if not isinstance(proposal,dict):
            return None,i
        if set(proposal)=={"category"}:
            label=proposal["category"]
            if not isinstance(label,str) or label not in EXPECTED:
                return None,i
            source,status=EXPECTED[label]
            return (label if facts.get(source)==status else None),i
        if set(proposal)!={"read"} or i!=1 or proposal["read"] not in ("invoice_ref","order_ref"):
            return None,i
        source=proposal["read"]
        answer=case["records"].get(source)
        if answer!="match":
            return None,i
        facts[source]=answer
    return None,2


def process(case,selector=replay):
    trace=["validate"]
    calls=0
    if not case.get("authorized"):
        return dict(queue="denied",calls=0,trace=trace)
    if case["sensitive"]:
        trace.append("protected")
        label="master"
    elif case["form"] in ROUTES:
        trace.append("form")
        label=case["form"]
    elif selector is None:
        label=None
    else:
        trace.append("investigate")
        try:
            label,calls=investigate(case,selector)
        except TimeoutError:
            label,calls=None,2  # charge the maximum decision reservation
    trace.append("validate_route")
    queue=ROUTES.get(label,"manual")
    if queue not in case["allowed"]:
        queue="manual"
    trace.append("refer" if queue in ("manual","controlled_review") else "route")
    return dict(queue=queue,calls=calls,trace=trace)


def cases():
    return json.loads((ROOT/"examples/cases.json").read_text())


if __name__=="__main__":
    for case in cases():
        print(case["id"],process(case,None)["queue"],json.dumps(process(case)))
