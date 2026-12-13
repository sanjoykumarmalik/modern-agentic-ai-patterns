"""Virtual time. Only a registered read can be repeated."""
import json
from pathlib import Path
from random import Random

# excerpt
def simulate(row, cfg):
    operation, budget, seed, script = row
    if operation not in ("lookup","submit") or type(budget) is not int or budget < 0:
        raise ValueError("bad request")
    rng = Random(seed)
    elapsed = 0
    starts = []
    status = "deadline"
    for i in range(cfg["attempts"]):
        if elapsed + cfg["slot"] > budget:
            break
        if i >= len(script):
            raise ValueError("fixture exhausted")
        code, duration, minimum = script[i]
        if any(type(v) is not int or v < 0 for v in (duration, minimum)):
            raise ValueError("bad timing")
        starts.append(elapsed)
        elapsed += min(duration, cfg["slot"])
        if duration > cfg["slot"]:
            code, minimum = "timeout", 0
        if code == "ok":
            status = "success"
            break
        if code not in ("throttled","busy","timeout"):
            status = "stop"
            break
        if operation != "lookup":
            status = "reconcile"
            break
        if i+1 == cfg["attempts"]:
            status = "exhausted"
            break
        ceiling = min(cfg["cap"],cfg["base"] * 2**i)
        delay = minimum + rng.randint(0,ceiling)
        if elapsed + delay + cfg["slot"] > budget:
            break
        elapsed += delay
    return dict(status=status, starts=starts, elapsed=elapsed)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([simulate(x,load("config")) for x in load("cases")],indent=2))
