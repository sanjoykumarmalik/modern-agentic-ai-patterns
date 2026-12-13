"""Serial reservations. No provider calls. Costs in integer microcredits."""
import json
from pathlib import Path

# excerpt
def settle(steps, cfg):
    left = cfg["limits"].copy()
    log = []
    def vector(v):
        if type(v) is not list or len(v)!=3 or any(type(n) is not int or n<0 for n in v):
            raise ValueError("invalid units")
        return [1]+v
    for proposed, actual in steps:
        hold = vector(proposed)
        if any(h>b for h,b in zip(hold,left)):
            log.append("denied")
            break
        left = [b-h for b,h in zip(left,hold)]
        if actual is None:
            log.append("pending")
            break
        used = vector(actual)
        left = [b+h-u for b,h,u in zip(left,hold,used)]
        if any(u>h for u,h in zip(used,hold)):
            log.append("breach")
            break
        log.append("settled")
    return dict(log=log,left=left)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([settle(x,load("config")) for x in load("cases")],indent=2))
