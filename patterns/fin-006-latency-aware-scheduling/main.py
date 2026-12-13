"""Deterministic schedule simulator. Durations are planning assumptions."""
import json
from pathlib import Path

# excerpt
def schedule(row,cfg):
    budget,elapsed,slots,optional=row
    if (any(type(x) is not int or x<0 for x in row[:3])
        or type(optional) is not bool):
        return {"mode":"invalid"}
    remaining=budget-elapsed
    tail=cfg["validate"]+cfg["return"]+cfg["margin"]
    window=remaining-tail
    base,extra=cfg["lookup"],cfg["context"]
    if not slots or base>window:
        return {"mode":"defer"}
    mode,path="core",base
    if optional:
        full=max(base,extra) if slots>=2 else base+extra
        if full<=window:
            mode,path=("parallel" if slots>=2 else "serial"),full
    return {"mode":mode,"planned_ms":path+tail,
            "slack_ms":remaining-path-tail}
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps([schedule(x,load("config")) for x in load("cases")],indent=2))
