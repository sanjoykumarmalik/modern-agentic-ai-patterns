def decide(tasks, budget):
    findings = {}
    for cost, source, claim, value in tasks:
        if cost > budget:
            return "partial"
        budget -= cost
        findings.setdefault(claim, set()).add(value)
    if any(len(values) > 1 for values in findings.values()):
        return "resolve conflict"
    return "verify sources" if findings else "no evidence"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
