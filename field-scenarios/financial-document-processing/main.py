def decide(lines, tax, stated, currency, seen, approved):
    if seen:
        return "reconcile existing"
    values = [*lines, tax, stated]
    if currency != "USD" or not lines or any(type(v) is not int or v < 0 for v in values):
        return "review fields"
    if sum(lines) + tax != stated:
        return "review total"
    return "ready for posting" if approved else "await approval"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
