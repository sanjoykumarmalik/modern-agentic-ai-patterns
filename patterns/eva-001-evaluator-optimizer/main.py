"""Offline specification repair with separate critic and generator."""
import json
from pathlib import Path

# excerpt
def critique(draft, facts, fields):
    issues = {}
    for field in fields:
        if field not in facts:
            issues[field] = "missing_source"
        elif field not in draft:
            issues[field] = "absent"
        elif draft[field] != facts[field]:
            issues[field] = "conflict"
    return issues

def revise(draft, facts, issues, mode):
    candidate = draft.copy()
    for field in issues:
        if field in facts and mode != "stuck":
            candidate[field] = facts[field]
            if mode == "single":
                break
    return candidate

def run(row, cfg):
    draft, facts, mode = row
    fields = cfg["fields"]
    limit = cfg["max_reviews"]
    if type(limit) is not int or not 1 <= limit <= 10:
        raise ValueError("invalid budget")
    if mode not in ("single", "batch", "stuck"):
        raise ValueError("invalid mode")
    for record in (draft, facts):
        if type(record) is not dict or not record.keys() <= set(fields):
            raise ValueError("invalid fields")
        if any(type(v) is not str or not v.strip() for v in record.values()):
            raise ValueError("invalid value")
    trace = []
    previous = None
    for turn in range(limit):
        issues = critique(draft, facts, fields)
        trace.append(issues)
        if not issues:
            status = "pass"
        elif "missing_source" in issues.values():
            status = "ask_owner"
        elif previous is not None and not set(issues) < previous:
            status = "stalled"
        elif turn + 1 == limit:
            status = "budget"
        else:
            previous = set(issues)
            draft = revise(draft, facts, issues, mode)
            continue
        return dict(status=status, draft=draft, trace=trace)
# excerpt

if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    print(json.dumps([run(x,cfg) for x in json.loads(Path("cases.json").read_text())],indent=2))
