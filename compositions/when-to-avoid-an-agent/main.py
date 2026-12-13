def decide(rows, required, maximum):
    for name, outcomes, time in rows:
        if len(outcomes) == len(required) and outcomes == required and time <= maximum:
            return name
    return "retain manual path"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
