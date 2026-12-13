"""Virtual monotonic clock. Each stage is a serial child of the gateway."""
import json
from pathlib import Path

# excerpt
def execute(row, cfg):
    budget, cancel, steps = row
    def millis(x):
        return type(x) is int and x >= 0
    if not millis(budget) or (cancel is not None and not millis(cancel)):
        raise ValueError("bad request clock")
    if type(steps) is not list or len(steps)!=len(cfg["stages"]):
        raise ValueError("bad plan")
    end = min(budget, cfg["maximum"])
    cutoff = max(0,end-cfg["reserve"])
    now = 0
    calls = []
    status = "complete"
    for name, pair in zip(cfg["stages"],steps):
        queue, work = pair
        if not millis(queue) or not millis(work):
            raise ValueError("bad duration")
        now = min(cutoff,now+queue)
        if cancel is not None and cancel <= now:
            status, now = "cancelled", cancel
            break
        allowance = min(cfg["caps"][name],cutoff-now)
        if allowance < cfg["minimum"]:
            status = "skip"
            break
        calls.append([name,now,allowance])
        now += min(work,allowance)
        if cancel is not None and cancel <= now:
            status, now = "cancelled", cancel
            break
        if work > allowance:
            status = "timeout"
            break
    return dict(status=status, calls=calls, elapsed=now, left=end-now)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([execute(x,load("config")) for x in load("cases")],indent=2))
