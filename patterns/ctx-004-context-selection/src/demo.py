import json
from pathlib import Path

REQUIRED = ("request", "carrier")

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, ids=[])

    if type(cfg["slots"]) is not int or cfg["slots"] < 0:
        raise ValueError("bad capacity")
    if type(x) is not list or len(x) > 40:
        return stop("invalid")
    if cfg["slots"] < len(REQUIRED):
        return stop("budget")
    groups = {k: [] for k in REQUIRED}
    seen = set()
    for r in x:
        if (type(r) is not dict or type(r.get("allowed")) is not bool
                or type(r.get("current")) is not bool):
            return stop("invalid")
        if (not r["allowed"] or not r["current"]
                or r.get("tenant") != cfg["tenant"] or r.get("case") != cfg["case"]):
            continue
        if (set(r) != {"id","tenant","case","kind","current","allowed","seq","text"}
                or any(type(r[k]) is not str or not r[k].strip()
                       or len(r[k]) > 32 for k in ("id","tenant","case"))
                or r["id"] in seen or r["kind"] not in REQUIRED + ("chatter",)
                or type(r["seq"]) is not int or r["seq"] < 0
                or type(r["text"]) is not str or not r["text"].strip()
                or len(r["text"]) > 300):
            return stop("invalid")
        seen.add(r["id"])
        if r["kind"] in REQUIRED:
            groups[r["kind"]].append(r)
    ids = []
    for records in groups.values():
        if not records:
            return stop("missing")
        latest = max(r["seq"] for r in records)
        top = [r["id"] for r in records if r["seq"] == latest]
        if len(top) != 1:
            return stop("ambiguous")
        ids.extend(top)
    return dict(status="selected", ids=ids)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
