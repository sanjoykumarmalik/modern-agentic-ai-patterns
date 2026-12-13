"""Measure durable closure once per eligible case at a shared watermark."""
import json
from pathlib import Path

# excerpt
def measure(rows, cfg):
    cutoff = cfg["close_by"]
    horizon = cutoff + cfg["observe"]
    seen = set()
    outcomes = {}
    for case, runs, events, watermark in rows:
        if type(case) is not str or not case or case in seen:
            raise ValueError("duplicate or invalid case")
        seen.add(case)
        if type(watermark) is not int or watermark < 0:
            raise ValueError("bad watermark")
        if type(runs) is not list or not runs or any(type(r) is not str or not r for r in runs):
            raise ValueError("bad linkage")
        if type(events) is not list:
            raise ValueError("bad ledger")
        unique = {}
        for key, hour, kind in events:
            if type(key) is not str or not key or type(hour) is not int or hour < 0:
                raise ValueError("bad event")
            if kind not in ("close","reopen","duplicate"):
                raise ValueError("bad event type")
            if key in unique and unique[key] != (hour,kind):
                raise ValueError("conflicting delivery")
            unique[key] = (hour,kind)
        values = list(unique.values())
        if watermark < horizon:
            result = "pending"
        elif not any(h <= cutoff and k == "close" for h,k in values):
            result = "late_or_open"
        elif any(h <= horizon and k != "close" for h,k in values):
            result = "rework"
        else:
            result = "durable"
        outcomes[case] = result
    return dict(outcomes=outcomes, eligible=len(seen),
                mature=sum(v!="pending" for v in outcomes.values()),
                durable=list(outcomes.values()).count("durable"))
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps(measure(load("cases"),load("config")),indent=2))
