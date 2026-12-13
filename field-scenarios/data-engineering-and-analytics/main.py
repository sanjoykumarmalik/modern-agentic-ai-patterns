def decide(snapshot, parents, amounts, expected, reviewed):
    if set(parents) != {"orders","returns"} or set(parents.values()) != {snapshot}:
        return "wait for parents"
    net = sum(amounts["orders"]) - sum(amounts["returns"])
    if net != expected:
        return "fail fixture"
    return "publish" if reviewed == snapshot else "await review"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
