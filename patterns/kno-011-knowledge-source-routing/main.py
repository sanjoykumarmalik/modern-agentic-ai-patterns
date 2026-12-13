from datetime import date
import json
from pathlib import Path

INTENTS = {"coverage":"entitlement", "steps":"procedure"}


def day(s):
    d = date.fromisoformat(s)
    if d.isoformat() != s:
        raise ValueError("canonical date required")
    return d


# excerpt
def route(label, when, down, cfg):
    if type(label) is not str or label not in INTENTS:
        return {"state":"clarify"}
    try:
        at = day(when)
    except (TypeError, ValueError):
        return {"state":"clarify"}
    key = (INTENTS[label], cfg["tenant"], cfg["product"])
    hits = [ref for kind, org, item, start, end, ref in cfg["catalog"]
            if (kind, org, item) == key and day(start) <= at < day(end)]
    if len(hits) != 1 or hits[0] not in cfg["grants"]:
        return {"state":"review"}
    if hits[0] in down:
        return {"state":"unavailable"}
    return {"state":"selected", "source":hits[0]}
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([route(*case,cfg) for case in cases], indent=2))
