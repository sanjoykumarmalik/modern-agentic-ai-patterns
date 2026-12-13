import json
import re
from pathlib import Path

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, tools=[], next=None)

    size, grants = cfg["page_size"], cfg["grants"]
    if (type(size) is not int or not 1 <= size <= 20
            or type(cfg["epoch"]) is not int or cfg["epoch"] < 1
            or type(grants) is not list or any(type(k) is not str for k in grants)):
        raise ValueError("invalid registry policy")
    if (type(x) is not dict or set(x)!={"epoch","cursor","entries"}
            or type(x["epoch"]) is not int or type(x["cursor"]) is not int
            or x["cursor"] < 0 or type(x["entries"]) is not list
            or len(x["entries"]) > 100):
        return stop("invalid")
    if x["epoch"] != cfg["epoch"]:
        return stop("stale")
    active, seen = {}, set()
    for row in x["entries"]:
        if type(row) is not list or len(row)!=3:
            return stop("invalid")
        key, version, state = row
        if (type(key) is not str or not re.fullmatch("[a-z]{1,24}",key)
                or type(version) is not int or version < 1
                or state not in ("active","draft","retired")):
            return stop("invalid")
        if (key,version) in seen or (state=="active" and key in active):
            return stop("conflict")
        seen.add((key,version))
        if state=="active":
            active[key]=version
    visible = [[k,v] for k,v in sorted(active.items()) if k in grants]
    i = x["cursor"]
    if i and (i >= len(visible) or i % size):
        return stop("invalid")
    end = i + size
    return dict(status="ok", tools=visible[i:end],
                next=end if end<len(visible) else None)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
