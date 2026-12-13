def decide(isolated, replay, coverage, rollback, live):
    if not isolated or not replay:
        return "rollback" if live else "block"
    if coverage < 99 or not rollback:
        return "freeze"
    return "one cohort"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
