"""Offline delegation decision. Internal records only, no token issuance."""
import json
from pathlib import Path

# excerpt
def issue(request, cfg):
    actor, case, action, audience, now, ttl = request
    if type(now) is not int or now < 0 or type(ttl) is not int or ttl <= 0:
        raise ValueError("invalid time")
    if actor != cfg["actor"] or audience != cfg["audience"] or case != cfg["case"]:
        return None
    if action not in cfg["subject_rights"] or action not in cfg["worker_rights"]:
        return None
    end = min(cfg["parent_end"], now+ttl, now+cfg["max_ttl"])
    if now >= end:
        return None
    return [cfg["subject"],cfg["tenant"],actor,case,action,audience,now,end]

def evaluate(row, cfg):
    request, use, minute, active = row
    grant = issue(request,cfg)
    if grant is None:
        return "refused"
    if active is not True:
        return "withdrawn"
    if type(minute) is not int or not grant[-2] <= minute < grant[-1]:
        return "expired"
    if use != grant[:6]:
        return "mismatch"
    return "eligible"
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([evaluate(x,read("config")) for x in read("cases")],indent=2))
