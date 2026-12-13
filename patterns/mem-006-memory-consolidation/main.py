import json
from pathlib import Path

CONFIG = json.loads(Path("config.json").read_text())

# core
def reconcile(events, cfg):
    if type(events) is not list or len(events) > cfg["limit"]:
        raise ValueError("batch")
    seen = {}
    for e in events:
        if type(e) is not list or len(e) != 4:
            raise ValueError("shape")
        key, origin, epoch, value = e
        if (type(key) is not str or not key.isascii() or not key.isalnum()
                or len(key) > 32 or origin not in cfg["sources"]
                or type(epoch) is not int or epoch < 1
                or value not in cfg["values"]):
            raise ValueError("event")
        if seen.setdefault(key, e) != e:
            raise ValueError("identity collision")
    current = max((e[2] for e in seen.values()), default=0)
    rows = [e for e in seen.values() if e[2] == current]
    choices = {e[3] for e in rows}
    status, value = "hold", None
    if "withdraw" in choices:
        status = "suppress"
    elif len(choices) > 1:
        status = "review"
    elif len({e[1] for e in rows}) >= cfg["minimum"]:
        status, value = "publish", rows[0][3]
    return dict(epoch=current, status=status, value=value,
                evidence=sorted(e[0] for e in rows))
# core

if __name__ == "__main__":
    print(json.dumps([reconcile(x, CONFIG) for x in
                      json.loads(Path("cases.json").read_text())], indent=2))
