"""Synthetic printer support notices. No equipment control."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ACTIONS={"paper":"supplies","network":"connectivity","unknown":"review"}


def classify(view):
    text=view["note"].lower()
    matches=[kind for kind,word in (("paper","paper"),("network","network")) if word in text]
    return {"kind":matches[0] if len(matches)==1 else "unknown"}


class Receiver:
    def __init__(self):
        self.seen={}
        self.high={}

    def receive(self,event,now,selector=classify):
        if (event.get("tenant")!="T7" or event.get("device")!="P2"
                or not isinstance(event.get("id"),str) or not event["id"]
                or type(event.get("seq")) is not int or event["seq"]<1
                or type(event.get("at")) is not int or not isinstance(event.get("note"),str)
                or event.get("code") not in ("paper","network","other")):
            return "invalid"
        stream=event["tenant"],event["device"]
        key=stream+(event["id"],)
        payload=tuple(event[k] for k in ("seq","at","code","note"))
        if key in self.seen:
            return "duplicate" if self.seen[key]==payload else "conflict"
        if not 0<=now-event["at"]<=60:
            return "time_review"
        if event["seq"]<=self.high.get(stream,0):
            return "obsolete"
        action=ACTIONS.get(event["code"])
        if action is None:
            try:
                p=selector({"note":event["note"]})
            except TimeoutError:
                p=None
            if isinstance(p,dict) and set(p)=={"kind"} and isinstance(p["kind"],str):
                action=ACTIONS.get(p["kind"])
            action=action or "review"
        self.seen[key]=payload
        self.high[stream]=event["seq"]
        return action


def cases():
    return json.loads((ROOT/"examples/events.json").read_text())


if __name__=="__main__":
    for policy in (None,classify):
        receiver=Receiver()
        decide=policy or (lambda _: {"kind":"unknown"})
        print("hybrid" if policy else "rules",[receiver.receive(e,100,decide) for e in cases()])
