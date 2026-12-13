def decide(permitted, isolated, limit, plan, baseline):
    if not (permitted and isolated):
        return "skip"
    if len(plan) > limit:
        return "over budget"
    if any(step not in ("fixture_read", "draft") for step in plan):
        return "blocked effect"
    return "same" if plan == baseline else "review difference"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
