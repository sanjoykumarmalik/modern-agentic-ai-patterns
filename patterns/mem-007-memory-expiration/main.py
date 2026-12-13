import json
from pathlib import Path
CFG=json.loads(Path("config.json").read_text())

# core
def readable(now, deadline, allowed, retired, version, cached):
    return (type(now) is int and type(deadline) is int
            and 0 <= now < deadline and allowed is True
            and retired is False and type(version) is int
            and type(cached) is int and version == cached > 0)

def sweep(record, copies, blocked, cfg):
    for name in sorted(record["pending"].copy()):
        if record["tries"][name] >= cfg["attempts"]:
            continue
        record["tries"][name] += 1
        if name in blocked:
            continue
        if copies.get(name) == record["version"]:
            del copies[name]
        record["pending"].remove(name)
# core

def simulate(case):
    now, allowed, revoke, cached, outages = case
    if (type(now) is not int or now < 0 or type(allowed) is not bool
        or type(revoke) is not bool or type(cached) is not int or cached < 1
        or type(outages) is not list or len(outages)>2
        or any(type(row) is not list or any(x not in CFG["copies"]
               for x in row) for row in outages)):
        raise ValueError("fixture")
    copies=dict.fromkeys(CFG["copies"],7)
    copies["cache"]=cached
    retired = revoke or now >= 100
    hit=readable(now,100,allowed,retired,7,cached)
    row=dict(version=7,pending=set(copies) if retired else set(),
             tries=dict.fromkeys(copies,0))
    for blocked in outages:
        sweep(row,copies,blocked,CFG)
    pending=sorted(row["pending"])
    state="active"
    if retired:
        state="cleared" if not pending else (
            "escalate" if any(row["tries"][x]>=CFG["attempts"]
                              for x in pending) else "pending")
    return dict(hit=hit,state=state,pending=pending,remaining=copies)

if __name__=="__main__":
    print(json.dumps([simulate(x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
