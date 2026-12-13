import json
from pathlib import Path

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, record=None)

    if (any(type(cfg[k]) is not int or cfg[k]<0 for k in ("now","age"))
            or any(type(cfg[k]) is not str or not cfg[k].strip()
                   for k in ("tenant","account","request"))):
        raise ValueError("bad binding")
    if type(x) is not dict or set(x)!={"ok","data"} or type(x["ok"]) is not bool:
        return stop("invalid")
    if not x["ok"]:
        return stop("upstream")
    r = x["data"]
    if (type(r) is not dict or set(r)!={"tenant","account","request","observed","state"}
            or any(type(r[k]) is not str or not r[k].strip()
                   for k in ("tenant","account","request"))
            or type(r["observed"]) is not int or r["observed"]<0
            or r["state"] not in ("open","paused")):
        return stop("schema")
    if r["tenant"]!=cfg["tenant"] or r["account"]!=cfg["account"]:
        return stop("scope")
    if r["request"]!=cfg["request"]:
        return stop("correlation")
    age = cfg["now"] - r["observed"]
    if age < 0:
        return stop("future")
    if age > cfg["age"]:
        return stop("stale")
    return dict(status="verified", record={"state":r["state"],"observed":r["observed"]})

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
