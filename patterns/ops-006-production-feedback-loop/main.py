def decide(review, scrubbed, old, candidate, expected, seen):
    if review != "confirmed" or scrubbed is not True:
        return "withhold"
    if seen:
        return "link existing"
    if old == expected:
        return "reproduce first"
    if candidate != expected:
        return "keep failing case"
    return "add regression"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
