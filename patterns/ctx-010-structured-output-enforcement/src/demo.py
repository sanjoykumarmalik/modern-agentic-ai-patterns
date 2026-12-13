import json
from pathlib import Path

def unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate key")
        out[key] = value
    return out

def reject_constant(token):
    raise ValueError("nonstandard number")

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, ticket=None)

    if (cfg["version"] != "t1" or type(cfg["max_bytes"]) is not int
            or not 1 <= cfg["max_bytes"] <= 4096):
        raise ValueError("bad contract")
    if type(x) is not dict or set(x) != {"finish","raw"}:
        return stop("invalid")
    if x["finish"] != "complete":
        return stop("incomplete")
    raw = x["raw"]
    if type(raw) is not str:
        return stop("invalid")
    try:
        if len(raw.encode("utf-8")) > cfg["max_bytes"]:
            return stop("size")
        obj = json.loads(raw, object_pairs_hook=unique, parse_constant=reject_constant)
    except (ValueError, RecursionError):
        return stop("syntax")
    if obj is None:
        return stop("abstain")
    if (type(obj) is not dict or set(obj) != {"version","queue","affected"}
            or obj["version"] != cfg["version"]
            or obj["queue"] not in ("delivery","access")
            or type(obj["affected"]) is not int or not 1 <= obj["affected"] <= 50):
        return stop("schema")
    return dict(status="candidate", ticket=obj)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
