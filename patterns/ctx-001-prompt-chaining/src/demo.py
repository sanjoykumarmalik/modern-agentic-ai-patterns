import json
from pathlib import Path

def run(x, cfg):
    calls = 0

    def stop(status, card=None):
        return dict(status=status, calls=calls, card=card or [])

    if type(cfg["calls"]) is not int or cfg["calls"] not in (1, 2):
        raise ValueError("bad call cap")
    if (type(x) is not dict or set(x) != {"revision","lines","extracted","draft"}
            or type(x["lines"]) is not list or not 1 <= len(x["lines"]) <= 20
            or any(type(v) is not str or len(v) > 160 or len(v.splitlines()) != 1
                   or v != v.strip() for v in x["lines"])):
        return stop("invalid")
    if x["revision"] != cfg["revision"]:
        return stop("stale")
    calls += 1
    a = x["extracted"]
    if (type(a) is not dict or set(a) != {"hours","day","hours_line","day_line"}
            or type(a["hours"]) is not int or not 2 <= a["hours"] <= 72
            or a["day"] not in ("Mon","Tue","Wed","Thu","Fri")):
        return stop("extraction")
    for key, label in (("hours","Response hours"), ("day","Review day")):
        i = a[key + "_line"]
        matches = [(j, line) for j,line in enumerate(x["lines"], 1)
                   if line.startswith(label + ":")]
        if type(i) is not int or matches != [(i, f"{label}: {a[key]}")]:
            return stop("extraction")
    record = {"hours": a["hours"], "day": a["day"]}
    if calls >= cfg["calls"]:
        return stop("budget")
    calls += 1
    allowed = [f"Response within {record['hours']} hours.",
               f"Review on {record['day']}."]
    draft = x["draft"]
    if draft != allowed and draft != allowed[::-1]:
        return stop("drafting")
    return stop("ready", draft)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
