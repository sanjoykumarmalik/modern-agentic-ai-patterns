def decide(case, permitted, supplied, destination):
    if not permitted or destination != "intake":
        return "withhold"
    found = {name for token, name in supplied if token == case}
    absent = sorted({"request","authorization","cover"} - found)
    return {"route":"intake","missing":absent} if absent else "administratively complete"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
