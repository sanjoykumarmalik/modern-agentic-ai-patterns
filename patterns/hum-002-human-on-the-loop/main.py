import json
from pathlib import Path


# excerpt
def simulate(detect, human, propagate, cfg):
    interval, size = cfg["interval"], cfg["batch"]
    if any(type(x) is not int or x<1 for x in [interval,size,cfg["limit"]]):
        raise ValueError("bounds")
    times = [human,propagate] + ([] if detect is None else [detect])
    if any(type(x) is not int or x<0 for x in times):
        raise ValueError("time")
    stop = None if detect is None else sum(times)
    changed = 0
    for i in range(0,cfg["limit"],size):
        tick = (i//size)*interval
        if stop is not None and stop<=tick:
            break
        changed += min(size,cfg["limit"]-i)
    return {"stop":stop,"changed":changed,
            "within_limit":changed<=cfg["window"]}
# excerpt


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([simulate(*case,cfg) for case in cases],indent=2))
