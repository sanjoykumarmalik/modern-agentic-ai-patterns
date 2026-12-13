def decide(enabled, owners):
    needs = {"resume":["checkpoint","gate"], "gate":["receipt"],
             "notice":["receipt"]}
    for name in sorted(enabled):
        for dep in needs.get(name, []):
            if dep not in enabled:
                return "missing " + dep
    if "resume" in enabled and "auto_commit" in enabled:
        return "conflict"
    for name in sorted(enabled):
        if len(owners.get(name, [])) != 1:
            return "owner " + name
    return "ready"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
