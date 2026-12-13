def decide(actions, limit):
    evidence = set()
    for action in actions:
        if action == "finish":
            return "answer" if evidence else "abstain"
        if action not in ("order", "carrier"):
            return "deny"
        if len(evidence) >= limit or action in evidence:
            return "stop"
        evidence.add(action)
    return "abstain"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
