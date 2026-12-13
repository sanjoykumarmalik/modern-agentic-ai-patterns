"""Pull only admitted items. Jobs remain upstream until accepted."""
import json
from pathlib import Path

# excerpt
def replay(ticks, cfg):
    low, high = cfg["low"], cfg["high"]
    if not 0 <= low < high:
        raise ValueError("invalid thresholds")
    upstream = buffer = done = 0
    paused = False
    trace = []
    for arrivals, capacity in ticks:
        if any(type(x) is not int or x < 0 for x in (arrivals,capacity)):
            raise ValueError("invalid counts")
        upstream += arrivals
        served = min(buffer,capacity)
        buffer -= served
        done += served
        if paused and buffer <= low:
            paused = False
        credit = 0 if paused else high-buffer
        pulled = min(upstream,credit)
        upstream -= pulled
        buffer += pulled
        if buffer == high:
            paused = True
        trace.append([pulled,buffer,upstream,"pause" if paused else "ready"])
    return dict(trace=trace,completed=done)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([replay(x,load("config")) for x in load("cases")],indent=2))
