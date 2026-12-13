import json
from pathlib import Path

# required facts, facts removed, facts added, duration in minutes
OPS = {
    "snapshot": ({"original"}, set(), {"backup"}, 2),
    "drain": ({"serving"}, {"serving"}, {"drained"}, 2),
    "apply": ({"backup","drained","original"}, {"original"}, {"new"}, 3),
    "probe": ({"new","drained"}, set(), {"healthy"}, 2),
    "restore_traffic": ({"healthy","drained"}, {"drained"}, {"serving"}, 1),
}

def run(x, cfg):
    def fail(reason, minutes=None):
        return dict(status="reject", reason=reason, minutes=minutes)

    if (not all(type(cfg[k]) is int and cfg[k] >= 0
                for k in ("revision","window","margin")) or cfg["scope"] != "stage"):
        raise ValueError("bad environment policy")
    if (type(x) is not dict or set(x) != {"target","revision","steps"}
            or type(x["target"]) is not str or type(x["revision"]) is not int
            or x["revision"] < 0 or type(x["steps"]) is not list
            or not 1 <= len(x["steps"]) <= 8):
        return fail("shape")
    if x["target"] != cfg["scope"]:
        return fail("scope")
    if x["revision"] != cfg["revision"]:
        return fail("stale")
    facts, seen = {"original","serving"}, set()
    minutes = cfg["margin"]
    for op in x["steps"]:
        if type(op) is not str or op not in OPS:
            return fail("operation")
        if op in seen:
            return fail("repeated")
        seen.add(op)
        required, removed, added, duration = OPS[op]
        if not required <= facts:
            return fail("prerequisite")
        facts = (facts - removed) | added
        minutes += duration
    if not {"new","healthy","serving"} <= facts or "drained" in facts:
        return fail("goal")
    if minutes > cfg["window"]:
        return fail("window", minutes)
    return dict(status="admit", reason="ok", minutes=minutes)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
