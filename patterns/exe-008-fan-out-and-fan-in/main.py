from pathlib import Path
import json


# excerpt
def join(rows, cfg):
    required = set(cfg["required"])
    allowed = required.union(cfg["optional"])
    seen = {}
    if len(rows)>12:
        return {"state":"review"}
    for name, result, tick in rows:
        if tick >= cfg["deadline"]:
            continue
        if name not in allowed or result not in ("yes","no") or tick < 0:
            return {"state":"review"}
        if name in seen and seen[name]!=result:
            return {"state":"review"}
        seen[name] = result
    missing = sorted(required - seen.keys())
    if missing:
        return {"state":"review","missing":missing}
    state = "ready" if all(seen[k]=="yes" for k in required) else "blocked"
    return {"state":state,"included":sorted(seen)}
# excerpt


def dispatch(cfg):
    return cfg["required"]+cfg["optional"]


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([join(x,cfg) for x in cases],indent=2))
