"""Synthetic returns advice. No refund or eligibility decisions."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
RULE_VERSION="R4"


def classify(note):
    text=note.lower()
    matches=[k for k in ("damage","exchange") if k in text]
    return {"topic":matches[0] if len(matches)==1 else "unknown"}


def route(c,selector=classify):
    def out(path,queue):
        return dict(path=path,queue=queue,version=RULE_VERSION)

    if c.get("scope_ok") is not True:
        return out("blocked","review")
    if (c.get("protected") is not False or c.get("policy")!=RULE_VERSION
            or type(c.get("days")) is not int or c["days"]<0
            or not isinstance(c.get("note"),str)):
        return out("hold","review")
    if c["days"]>30:
        return out("hold","review")
    if (c.get("reason")=="unopened" and c.get("standard_item") is True
            and c.get("proof") is True and not c["note"].strip()):
        return out("fast","standard_instructions")
    if not c["note"].strip() or c.get("allow_text") is not True:
        return out("hold","review")
    try:
        proposal=selector(c["note"])
    except TimeoutError:
        return out("interpret","review")
    if not isinstance(proposal,dict) or set(proposal)!={"topic"}:
        return out("interpret","review")
    topic=proposal["topic"]
    queue="review"
    if topic=="damage" and c.get("damage_report") is True:
        queue="damage_desk"
    if topic=="exchange" and c.get("exchange_request") is True:
        queue="exchange_desk"
    return out("interpret",queue)


def cases():
    return json.loads((ROOT/"examples/returns.json").read_text())


if __name__=="__main__":
    for c in cases():
        print(c["id"], json.dumps(route(c)))
