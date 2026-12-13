import json
from pathlib import Path

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, channel=None, revision=None)

    scope = ("tenant","subject","purpose")
    if (any(type(cfg[k]) is not str or not cfg[k] for k in scope)
            or type(cfg["day"]) is not int or cfg["day"]<0):
        raise ValueError("bad binding")
    if type(x) is not list or len(x)>30:
        return stop("invalid")
    active = []
    for r in x:
        if type(r) is not dict:
            return stop("invalid")
        if any(r.get(k)!=cfg[k] for k in scope):
            continue
        if (set(r) != set(scope)|{"revision","effective","until","source","approved","value"}
                or type(r["revision"]) is not int or r["revision"]<1
                or type(r["effective"]) is not int or r["effective"]<0
                or type(r["approved"]) is not bool
                or r["source"] not in ("profile","chat")
                or r["value"] not in ("email","phone","withdraw")):
            return stop("invalid")
        end = r["until"]
        if r["value"]=="withdraw":
            if end is not None:
                return stop("invalid")
        elif type(end) is not int or end <= r["effective"]:
            return stop("invalid")
        if r["source"]=="profile" and r["approved"] and r["effective"]<=cfg["day"]:
            active.append(r)
    if not active:
        return stop("missing")
    latest = max(r["revision"] for r in active)
    top = [r for r in active if r["revision"]==latest]
    if len(top)!=1:
        return stop("conflict")
    winner = top[0]
    if winner["value"]=="withdraw":
        return stop("withdrawn")
    if cfg["day"] >= winner["until"]:
        return stop("expired")
    return dict(status="found",channel=winner["value"],revision=latest)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
