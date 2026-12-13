import json
FIELDS = ("impact", "owner", "next_update")

def valid(draft, evidence):
    return type(draft) is dict and all(
        key in FIELDS and type(ref) is str and ref in evidence
        and evidence[ref]["field"] == key for key, ref in draft.items())

# excerpt
def refine(model, evidence, rounds):
    if type(rounds) is not int or not 0 <= rounds <= 3:
        raise ValueError("rounds")
    best = model("draft", {}, [])
    if not valid(best, evidence):
        return {}, "bad_draft"
    for _ in range(rounds):
        missing = [k for k in FIELDS if k not in best]
        if not missing:
            break
        issues = model("critic", best.copy(), [])
        if (type(issues) is not list or not issues
                or any(k not in missing for k in issues)
                or len(set(issues)) != len(issues)):
            return best, "bad_feedback"
        new = model("editor", best.copy(), issues)
        if not valid(new, evidence):
            return best, "unsupported"
        if any(new.get(k) != v for k, v in best.items()):
            return best, "regression"
        added = set(new) - set(best)
        if not added:
            return best, "stalled"
        if not added.issubset(issues):
            return best, "scope"
        best = new
    return best, "ready" if len(best) == len(FIELDS) else "limit"
# end

def run(case, cfg):
    evidence = case["evidence"]
    if type(evidence) is not dict or not all(
        type(k) is str and k and type(v) is dict and v.get("field") in FIELDS
        and type(v.get("text")) is str and v["text"].strip()
        for k,v in evidence.items()):
        raise ValueError("evidence")
    trace = []
    def model(role, current, issues):
        trace.append(role)
        replies = case["replies"]
        return replies[len(trace)-1] if len(trace)<=len(replies) else None
    best, status = refine(model, evidence, cfg["rounds"])
    return dict(status=status, trace=trace, refs=best,
                proposal={k:evidence[v]["text"] for k,v in best.items()}
                if status=="ready" else None)

if __name__ == "__main__":
    import sys
    from pathlib import Path
    path = Path(sys.argv[1] if len(sys.argv)>1 else "examples/input.json")
    data = json.loads(path.read_text())
    settings = json.loads(Path("config.json").read_text())
    print(json.dumps([run(case, settings) for case in data], indent=2, sort_keys=True))
