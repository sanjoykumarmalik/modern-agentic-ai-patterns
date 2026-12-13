"""Exercise only known local fixtures, never load submitted code."""
import json
from pathlib import Path

# excerpt
def candidate(kind, minute, pending, moved):
    due = minute >= 240
    if kind == "late":
        due = minute > 240
    if kind == "broken":
        raise RuntimeError("synthetic candidate fault")
    if due and pending and (not moved or kind == "repeat"):
        return "transfer"
    return "wait"

def verify(kind, cases):
    if kind not in ("correct", "late", "repeat", "broken"):
        raise ValueError("unknown fixture")
    if not 1 <= len(cases) <= 100:
        raise ValueError("invalid suite size")
    failures = []
    seen = set()
    for key, events, expected in cases:
        if type(key) is not str or not key or key in seen:
            raise ValueError("invalid case")
        seen.add(key)
        if type(events) is not list or not 1 <= len(events) <= 20:
            raise ValueError("invalid history")
        if type(expected) is not list or len(expected) != len(events):
            raise ValueError("missing oracle")
        if any(x not in ("wait","transfer") for x in expected):
            raise ValueError("bad oracle")
        actual = []
        moved = False
        for minute, pending in events:
            if type(minute) is not int or minute < 0 or type(pending) is not bool:
                raise ValueError("bad event")
            try:
                action = candidate(kind, minute, pending, moved)
            except RuntimeError:
                actual.append("fault")
                break
            actual.append(action)
            moved = moved or action == "transfer"
        if actual != expected:
            failures.append([key, actual])
    return dict(kind=kind, status="fail" if failures else "pass", failures=failures)
# excerpt

if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([verify(k,cases) for k in cfg["fixtures"]],indent=2))
