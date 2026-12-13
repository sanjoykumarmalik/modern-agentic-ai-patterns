"""One vendor change per isolated simulation. Directory is trusted."""
import json
from pathlib import Path

# excerpt
def review(row, cfg):
    maker, checker, revision, verdict, now, live = row
    if any(type(x) is not int or x < 0 for x in (revision, now, live)):
        raise ValueError("invalid version or time")
    if not all(type(x) is str and x for x in (maker, checker, verdict)):
        raise ValueError("invalid identity or decision")
    people = cfg["accounts"]
    if maker not in people or checker not in people:
        return "unknown"
    m, c = people[maker], people[checker]
    if m[0] == c[0]:
        return "self_review"
    if "make" not in m[1] or "check" not in c[1]:
        return "forbidden"
    if m[2] != cfg["tenant"] or c[2] != cfg["tenant"]:
        return "wrong_tenant"
    if now >= cfg["expires"]:
        return "expired"
    if revision != cfg["proposal"] or live != cfg["base"]:
        return "stale"
    if verdict not in ("approve", "reject"):
        raise ValueError("invalid decision")
    return "ready" if verdict == "approve" else "rejected"
# excerpt

if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    print(json.dumps([review(r,cfg) for r in json.loads(Path("cases.json").read_text())],indent=2))
