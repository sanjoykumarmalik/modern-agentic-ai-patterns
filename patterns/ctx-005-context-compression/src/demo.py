import json
from pathlib import Path
from datetime import date

def encode(record):
    return json.dumps(record, sort_keys=True, separators=(",",":"),
                      ensure_ascii=False).encode()

def run(x, cfg):
    def stop(reason, size=0):
        return dict(status=reason, record=None, bytes=size)

    if type(cfg["bytes"]) is not int or cfg["bytes"] <= 0:
        raise ValueError("bad byte cap")
    if type(x) is not list or not 1 <= len(x) <= 100:
        return stop("invalid")
    state = {}
    for i, pair in enumerate(x, 1):
        if (type(pair) is not list or len(pair) != 2
                or any(type(v) is not str or not 1 <= len(v) <= 300 for v in pair)):
            return stop("invalid")
        kind, value = pair
        if kind == "note":
            continue
        if kind == "status" and value in ("transit","depot","delivered"):
            state["status"] = [value,i]
        elif kind in ("date","reject"):
            try:
                if date.fromisoformat(value).isoformat() != value:
                    return stop("invalid")
            except ValueError:
                return stop("invalid")
            if kind == "reject":
                prior = state.get("date")
                if not prior or prior[:2] != ["proposed",value]:
                    return stop("conflict")
            state["date"] = ["proposed" if kind == "date" else "rejected",value,i]
        elif kind == "open" and value == "trace" and "open" not in state:
            state["open"] = [value,i]
        elif kind == "close" and value == "trace" and "open" in state:
            del state["open"]
        else:
            return stop("invalid")
    if "status" not in state:
        return stop("missing")
    size = len(encode(state))
    if size > cfg["bytes"]:
        return stop("budget", size)
    return dict(status="compact", record=state, bytes=size)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
