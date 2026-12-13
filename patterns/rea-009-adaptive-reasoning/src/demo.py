import json
from pathlib import Path

QUEUES = ("access", "billing")

def run(x, cfg):
    cap, extra = cfg["units"], cfg["extra"]
    if any(type(v) is not int or v < 1 for v in (cap, extra)):
        raise ValueError("invalid budget")
    spent = 0

    def finish(reason, queue=None):
        return dict(queue=queue, reason=reason, units=spent)

    if (type(x) is not dict or set(x) != {"rule","first","note","focused"}
            or x["rule"] not in QUEUES or type(x["note"]) is not bool):
        return finish("invalid")
    spent += 1
    first = x["first"]
    if first not in QUEUES + ("unknown",):
        return finish("unavailable")
    if first == x["rule"]:
        return finish("agree", first)
    if not x["note"]:
        return finish("no_note")
    if spent + extra > cap:
        return finish("budget")
    spent += extra
    second = x["focused"]
    if second not in QUEUES + ("unknown",):
        return finish("unavailable")
    if second == "unknown" or second not in (first, x["rule"]):
        return finish("unresolved")
    return finish("resolved", second)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
