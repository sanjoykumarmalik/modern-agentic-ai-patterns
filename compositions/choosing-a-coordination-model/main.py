def decide(independent, specialist, transfer, accepted):
    if transfer:
        return "new owner" if accepted else "original owner waits"
    if specialist:
        return "delegate and retain"
    return "parallel join" if independent else "sequence"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
