def decide(event, pinned, target, approved, compatible, open_runs):
    if event == "retire":
        return "drain" if open_runs else "retire"
    if event == "resume":
        return pinned if pinned in approved else "hold"
    if event in ("new", "rollback") and target in approved and compatible:
        return target
    return "hold"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
