import json
from pathlib import Path

def positive(n):
    return type(n) is int and n > 0

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, kept=[], input_units=None, slack=None)

    if not all(positive(cfg[k]) for k in ("window","output","guard")):
        raise ValueError("bad capacity configuration")
    limit = cfg["window"] - cfg["output"] - cfg["guard"]
    required = ("fixed","question","rule","exception")
    if (type(x) is not dict or set(x) != set(required) | {"optional","adjustment"}
            or not all(positive(x[k]) for k in required)
            or type(x["adjustment"]) is not int or x["adjustment"] < 0
            or type(x["optional"]) is not list or len(x["optional"]) > 20):
        return stop("invalid")
    size = sum(x[k] for k in required)
    kept, seen = [], set()
    for pair in x["optional"]:
        if type(pair) is not list or len(pair) != 2:
            return stop("invalid")
        name, units = pair
        if (type(name) is not str or not name.strip() or len(name) > 32
                or name in seen or not positive(units)):
            return stop("invalid")
        seen.add(name)
        if size + units <= limit:
            kept.append((name,units))
            size += units

    size += x["adjustment"]
    while size > limit and kept:
        size -= kept.pop()[1]
    if size > limit:
        return stop("overflow")
    return dict(status="ready", kept=[k for k,_ in kept],
                input_units=size, slack=limit-size)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
