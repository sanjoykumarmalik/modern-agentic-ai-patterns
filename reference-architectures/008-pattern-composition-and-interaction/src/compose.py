"""Deterministic fault injection. Count attempted calls, never send them."""
from dataclasses import dataclass
from threading import Lock


class Budget:
    def __init__(self, limit):
        if type(limit) is not int or limit < 0:
            raise ValueError("invalid limit")
        self.left = limit
        self.lock = Lock()

    def reserve(self):
        with self.lock:
            if not self.left:
                return False
            self.left -= 1
            return True


@dataclass(frozen=True)
class Approval:
    intent: str
    slot: str
    expires: int


def allowed(ticket, intent, slot, now):
    return (ticket.intent, ticket.slot)==(intent, slot) and now<ticket.expires


def investigate(attempts, budget, success_at=None):
    if len(attempts)!=3 or any(type(v) is not int or v<1 for v in attempts):
        raise ValueError("three positive attempt counts required")
    events=[]
    for workflow in range(1,attempts[0]+1):
        for adapter in range(1,attempts[1]+1):
            for sdk in range(1,attempts[2]+1):
                if not budget.reserve():
                    return "budget",events
                events.append((workflow,adapter,sdk))
                if len(events)==success_at:
                    return "matched",events
    return "exhausted",events


if __name__=="__main__":
    for label,levels,cap in (("nested",(3,2,3),18),("guarded",(3,2,3),4),
                             ("single",(1,1,4),4)):
        for success in (None,4,5):
            reason,events=investigate(levels,Budget(cap),success)
            print(label, success, reason, len(events))
