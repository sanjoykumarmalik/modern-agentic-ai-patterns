def decide(in_scope, sensitive, reversible, approved, revoked):
    if revoked or not in_scope:
        return "deny"
    if sensitive or not reversible:
        return "one approved action" if approved else "wait"
    return "bounded action"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
