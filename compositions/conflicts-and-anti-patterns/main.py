from math import prod

def decide(attempts, maximum, current, approved, path):
    faults = []
    if prod(attempts) > maximum:
        faults.append("retry multiplication")
    if not approved or current != approved:
        faults.append("approval mismatch")
    if len(path) != len(set(path)):
        faults.append("cycle")
    return faults or ["within bounds"]

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
