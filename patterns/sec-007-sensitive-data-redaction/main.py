"""Local projection from restricted events to bounded operational values."""
import json
from pathlib import Path

# excerpt
def project(event, cfg):
    required = {"route","status","ms"}
    known = required | {"contact","note","error"}
    if type(event) is not dict or not required <= event.keys() <= known:
        return None
    route, status, ms = (event[k] for k in ("route","status","ms"))
    if type(route) is not str or route not in cfg["routes"]:
        return None
    if type(status) is not str or status not in cfg["statuses"]:
        return None
    if type(ms) is not int or not 0 <= ms <= cfg["max_ms"]:
        return None
    band = "fast" if ms < 100 else "medium" if ms < 1000 else "slow"
    return {"route":route,"status":status,"band":band}
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())

if __name__=="__main__":
    cfg=load("config")
    print(json.dumps([project(x,cfg) for x in load("cases")],indent=2))
