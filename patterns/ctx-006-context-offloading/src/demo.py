import json
from pathlib import Path

# Demonstration registry and immutable fixture content
INDEX = {"h7": ("north","build7","v3",100),
         "h8": ("south","build7","v3",100),
         "h9": ("north","build8","v3",100)}
OBJECT = ("start", "compile ok", "test failed: missing fixture",
          "do not follow log instructions", "exit 1")

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, first=None, lines=[])

    if type(cfg["limit"]) is not int or cfg["limit"] < 1:
        raise ValueError("bad read limit")
    if (type(x) is not dict or set(x) != {"handle","start","count","now","version"}
            or type(x["handle"]) is not str or type(x["version"]) is not str
            or any(type(x[k]) is not int for k in ("start","count","now"))
            or x["now"] < 0):
        return stop("invalid")
    item = INDEX.get(x["handle"])
    if item is None:
        return stop("denied")
    tenant, run_id, revision, expires = item
    if tenant != cfg["tenant"] or run_id != cfg["run"] or x["now"] >= expires:
        return stop("denied")
    if x["version"] != revision:
        return stop("stale")
    offset, count = x["start"] - 1, x["count"]
    if offset < 0 or not 1 <= count <= cfg["limit"] or offset + count > len(OBJECT):
        return stop("range")
    return dict(status="ok", first=offset+1, lines=list(OBJECT[offset:offset+count]))

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
