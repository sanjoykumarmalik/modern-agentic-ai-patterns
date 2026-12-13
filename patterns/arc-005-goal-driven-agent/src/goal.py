"""Offline goal controller for one synthetic order."""
import json
from pathlib import Path
from dataclasses import dataclass

ROOT=Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Goal:
    order: str = "O7"
    units: int = 2
    destination: str = "D4"
    by_day: int = 5


def satisfied(g,s):
    return (s["order"]==g.order and s["destination"]==g.destination and
            s["units"]==g.units and s["held"]==g.units and 1<=s["arrival"]<=g.by_day
            and s["address_ok"] is True and s["cancelled"] is False)


def choose(view):
    if "verify_address" in view["allowed"]:
        return {"action":"verify_address"}
    return {"action":"reserve" if "reserve" in view["allowed"] else "review"}


def run(case,selector=choose,limit=2):
    if type(limit) is not int or limit<0:
        raise ValueError("invalid limit")
    goal=Goal()
    state=dict(case["state"])
    trace=[]

    def end(code):
        return dict(result=code,trace=trace,held=state["held"])

    while True:
        if state["cancelled"]:
            return end("cancelled")
        if (state["order"]!=goal.order or state["units"]!=goal.units
                or state["destination"]!=goal.destination):
            return end("scope_changed")
        if satisfied(goal,state):
            return end("ready")
        if not 1<=state["arrival"]<=goal.by_day or state["held"] not in (0,goal.units):
            return end("review")
        if len(trace)>=limit:
            return end("limit")
        allowed=[]
        if not state["address_ok"]:
            allowed.append("verify_address")
        elif state["held"]==0 and case["permit_hold"]:
            allowed.append("reserve")
        proposal=selector({"allowed":tuple(allowed),"held":state["held"]})
        if proposal=={"action":"review"}:
            return end("review")
        if (not isinstance(proposal,dict) or set(proposal)!={"action"}
                or proposal["action"] not in allowed):
            return end("denied")
        action=proposal["action"]
        trace.append(action)
        if action=="verify_address":
            state["address_ok"]=case["verified_address"]
            if not state["address_ok"]:
                return end("review")
        else:
            if case["reservation"]=="unknown":
                return end("reconcile")
            if case["reservation"]!="accepted":
                return end("review")
            state["held"]=case["observed_hold"]
            if state["held"]!=goal.units:
                return end("reconcile")


def cases():
    return json.loads((ROOT/"examples/orders.json").read_text())


if __name__=="__main__":
    for c in cases():
        print(c["id"],json.dumps(run(c)))
