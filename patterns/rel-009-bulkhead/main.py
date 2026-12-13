"""Replay deterministic arrivals against shared and partitioned capacity."""
import json,heapq
from pathlib import Path

# excerpt
def run(events, cfg, shared):
    caps = cfg["slots"]
    pools = {"all":[]} if shared else {k:[] for k in caps}
    accepted, deferred = [], []
    seen = set()
    last = 0
    for at, key, lane, duration in events:
        if lane not in caps or type(key) is not str or not key or key in seen:
            raise ValueError("invalid work")
        if type(at) is not int or at < last or type(duration) is not int or duration <= 0:
            raise ValueError("bad clock")
        last = at
        seen.add(key)
        pool = pools["all" if shared else lane]
        capacity = sum(caps.values()) if shared else caps[lane]
        while pool and pool[0] <= at:
            heapq.heappop(pool)
        if len(pool) >= capacity:
            deferred.append(key)
        else:
            heapq.heappush(pool, at+duration)
            accepted.append(key)
    return dict(accepted=accepted,deferred=deferred)
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    cfg=read("config")
    print(json.dumps([dict(shared=run(x,cfg,True),split=run(x,cfg,False))
                      for x in read("cases")],indent=2))
