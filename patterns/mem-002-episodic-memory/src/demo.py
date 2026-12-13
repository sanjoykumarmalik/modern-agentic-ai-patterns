import json
from pathlib import Path

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, episode=None)

    if (any(type(cfg[k]) is not int or cfg[k]<0 for k in ("now","max_age"))
            or type(cfg["tenant"]) is not str or not cfg["tenant"]):
        raise ValueError("bad recall policy")
    if (type(x) is not dict or set(x)!={"symptom","build","episodes"}
            or x["symptom"] not in ("delayed","duplicate")
            or type(x["build"]) is not int or x["build"]<1
            or type(x["episodes"]) is not list or len(x["episodes"])>50):
        return stop("invalid")
    seen, matches = set(), []
    for e in x["episodes"]:
        if type(e) is not dict:
            return stop("invalid")
        if e.get("tenant")!=cfg["tenant"]:
            continue
        if (set(e)!={"id","tenant","symptom","build","day","reviewed","outcome","action"}
                or type(e["id"]) is not str or not e["id"].strip() or e["id"] in seen
                or type(e["day"]) is not int or type(e["build"]) is not int
                or e["build"]<1 or e["day"]<0 or type(e["reviewed"]) is not bool
                or e["symptom"] not in ("delayed","duplicate")
                or e["outcome"] not in ("resolved","failed","unknown")
                or e["action"] not in ("check_lag","compare_keys")):
            return stop("invalid")
        seen.add(e["id"])
        if (e["reviewed"] and e["outcome"]=="resolved"
                and 0 <= cfg["now"]-e["day"] <= cfg["max_age"]
                and e["build"]==x["build"] and e["symptom"]==x["symptom"]):
            matches.append(e)
    if not matches:
        return stop("none")
    latest = max(e["day"] for e in matches)
    top = [e for e in matches if e["day"]==latest]
    if len({e["action"] for e in top})!=1:
        return stop("conflict")
    hit = min(top,key=lambda e:e["id"])
    fields = ("id","day","symptom","build","action","outcome")
    return dict(status="recalled",episode={k:hit[k] for k in fields})

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
