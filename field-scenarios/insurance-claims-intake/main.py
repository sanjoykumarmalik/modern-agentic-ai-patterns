def decide(case, documents, granted, receipt):
    if not granted:
        return "hold access"
    present = {kind for owner, kind, readable in documents
               if case == owner and readable}
    missing = sorted({"form","incident","inventory"} - present)
    if missing:
        return missing
    return "assign adjuster" if receipt else "await audit receipt"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
