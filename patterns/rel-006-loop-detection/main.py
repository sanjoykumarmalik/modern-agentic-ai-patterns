"""Replay canonical read proposals using a trusted evidence revision."""
import json
from pathlib import Path

# excerpt
def detect(steps, cfg):
    seen = {}
    last = 0
    calls = []
    status = "input_end"
    for target, cursor, revision in steps:
        if len(calls) >= cfg["limit"]:
            status = "budget"
            break
        if type(revision) is not int or revision < last:
            raise ValueError("stale evidence revision")
        if target not in cfg["aliases"] or type(cursor) is not str:
            raise ValueError("invalid proposal")
        last = revision
        operation = cfg["aliases"][target]
        key = (operation,cursor,revision)
        if key in seen:
            return dict(status="loop", calls=calls, first=seen[key],
                        period=len(calls)-seen[key])
        seen[key] = len(calls)
        calls.append(operation)
    return dict(status=status,calls=calls,first=None,period=None)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([detect(x,load("config")) for x in load("cases")],indent=2))
