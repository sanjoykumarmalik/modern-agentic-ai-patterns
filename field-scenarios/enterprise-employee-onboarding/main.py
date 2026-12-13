def decide(required, existing, created, approval, active):
    if not active or approval == "denied":
        return {"revoke": sorted(set(created) - set(existing))}
    if approval != "granted":
        return "pause"
    if set(created) - set(required):
        return "review excess"
    missing = sorted(set(required) - set(existing) - set(created))
    return {"request":missing} if missing else "verify access"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
