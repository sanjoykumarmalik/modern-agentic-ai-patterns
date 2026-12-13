"""Offline policy demonstration. All effects are simulated."""
import hashlib
import json
from dataclasses import dataclass,replace
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Draft:
    tenant: str
    actor: str
    case: str
    recipient: str
    body: str
    intent: str


@dataclass(frozen=True)
class Ticket:
    digest: str
    reviewer: str
    expires: int


def digest(d):
    data=["dispatch-v1",d.tenant,d.actor,d.case,d.recipient,d.body,d.intent]
    return hashlib.sha256(json.dumps(data,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()


class Gate:
    def __init__(self):
        self.scope=("T7","operator","C42")
        self.reviewers={"reviewer"}
        self.permissions={"draft","dispatch"}
        self.stopped=False
        self.accepted={}

    def decide(self,d,action,ticket=None,now=0):
        if self.stopped:
            return "stopped"
        if (d.tenant,d.actor,d.case)!=self.scope or action not in self.permissions:
            return "denied"
        if action=="draft":
            return "draft_only"
        if action!="dispatch" or not d.intent or not d.body or not d.recipient:
            return "denied"
        key=(d.tenant,d.intent)
        fingerprint=digest(d)
        if key in self.accepted:
            return "prior_result" if self.accepted[key]==fingerprint else "conflict"
        if ticket is None:
            return "approval_required"
        if ticket.reviewer==d.actor or ticket.reviewer not in self.reviewers:
            return "reviewer_denied"
        if now>=ticket.expires:
            return "expired"
        if ticket.digest!=fingerprint:
            return "changed"
        self.accepted[key]=fingerprint
        return "simulated_dispatch"


def sample():
    return Draft(**json.loads((ROOT/"examples/draft.json").read_text()))


if __name__=="__main__":
    d=sample()
    g=Gate()
    t=Ticket(digest(d),"reviewer",10)
    print(g.decide(d,"draft"))
    print(g.decide(d,"dispatch"))
    print(g.decide(replace(d,body="Revised"),"dispatch",t,4))
    print(g.decide(d,"dispatch",t,4))
    print(g.decide(d,"dispatch",t,5))
    print(g.decide(replace(d,recipient="changed"),"dispatch",t,6))
