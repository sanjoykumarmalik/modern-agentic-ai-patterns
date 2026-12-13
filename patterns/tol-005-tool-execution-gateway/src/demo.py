import json
from pathlib import Path

def natural(v):
    return type(v) is int and v >= 0

def run(x, cfg):
    if (not natural(cfg["ceiling"]) or not natural(cfg["version"])
            or type(cfg["enabled"]) is not bool):
        raise ValueError("bad policy")
    calls, used = 0, None

    def stop(reason):
        return dict(status=reason, calls=calls, used=used)

    if (type(x) is not dict or set(x)!={"proposal","approval","now","used","fault"}
            or not natural(x["now"]) or not natural(x["used"])
            or x["fault"] not in (None,"policy","timeout")):
        return stop("invalid")
    used = x["used"]
    p = x["proposal"]
    if p is None:
        return stop("review")
    if (type(p) is not dict or set(p)!={"ticket","label"}
            or type(p["ticket"]) is not str or p["label"] not in ("follow_up","resolved")):
        return stop("invalid")
    if not cfg["enabled"] or (cfg["tenant"],cfg["actor"],p["ticket"]) != ("north","desk7","T1"):
        return stop("denied")
    if x["fault"] == "policy":
        return stop("unavailable")
    if used >= cfg["ceiling"]:
        return stop("limit")

    a = x["approval"]
    expected = dict(p,tenant=cfg["tenant"],actor=cfg["actor"],version=cfg["version"])
    if (type(a) is not dict or set(a)!=set(expected)|{"expires"}
            or not natural(a["expires"]) or not natural(a["version"])
            or any(a[k]!=v for k,v in expected.items())):
        return stop("review")
    if x["now"] >= a["expires"]:
        return stop("expired")
    used += 1
    calls += 1
    if x["fault"] == "timeout":
        return stop("reconcile")
    return stop("confirmed")

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
