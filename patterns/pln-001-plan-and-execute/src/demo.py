import json
from pathlib import Path

def run(x, cfg):
    calls = []

    def stop(status):
        return {"status": status, "calls": calls}

    if (type(x) is not dict or set(x) != {"groups","plan","approved","live","fault"}
            or type(x["groups"]) is not bool or type(x["live"]) is not list):
        return stop("rejected")
    required = ["inspect"] + (["map_groups"] if x["groups"] else [])
    required += ["preview", "compare"]
    if (cfg["target"] != "pilot" or type(cfg["max_steps"]) is not int
            or not isinstance(cfg["revision"], str) or not cfg["revision"]
            or x["plan"] != required or len(required) > cfg["max_steps"]):
        return stop("rejected")
    if x["approved"] != required:
        return stop("review")

    source = {"A": "old"} if x["groups"] else {"A": "local"}
    snapshot, mapping, preview = {}, {}, {}
    for i, op in enumerate(required):
        if i >= len(x["live"]) or x["live"][i] != cfg["revision"]:
            return stop("stale")
        calls.append(op)
        if x["fault"] == op:
            return stop("failed")
        if op == "inspect":
            snapshot = source.copy()
        elif op == "map_groups":
            mapping = {"old": "new"}
        elif op == "preview":
            preview = {k: mapping.get(v, v) for k, v in snapshot.items()}
            if x["fault"] == "drop_row":
                preview.clear()
        elif op == "compare":
            expected = {"A": "new" if x["groups"] else "local"}
            if preview != expected:
                return stop("mismatch")
    return stop("ready")

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
