import json
from pathlib import Path

def run(x, cfg):
    width, cap = cfg["width"], cfg["ticks"]
    if any(type(v) is not int or not 1 <= v <= 64 for v in (width, cap)):
        raise ValueError("bad horizon")
    confirmed, forecast = [], []
    seen = set()

    def stop(reason):
        return dict(status=reason, confirmed=confirmed,
                    forecast=forecast if reason == "done" else [])

    if (type(x) is not dict or set(x) != {"start","windows"}
            or type(x["start"]) is not int or x["start"] < 0
            or type(x["windows"]) is not list or not x["windows"]):
        return stop("invalid")
    for tick, row in enumerate(x["windows"]):
        if tick >= cap:
            return stop("limit")
        if type(row) is not list or len(row) != width:
            return stop("invalid")
        active = [v for v in row if v is not None]
        if any(type(v) is not str or len(v) != 1 or not "A" <= v <= "Z"
               for v in active):
            return stop("invalid")
        if len(active) != len(set(active)) or seen.intersection(active):
            return stop("conflict")
        now = x["start"] + tick
        if row[0] is not None:
            confirmed.append([now, row[0]])
            seen.add(row[0])
        forecast = [[now+i, v] for i, v in enumerate(row) if i and v is not None]
    return stop("done")

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
