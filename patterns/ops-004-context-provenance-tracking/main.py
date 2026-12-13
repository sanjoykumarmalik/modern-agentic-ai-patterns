def decide(candidates, budget, sent):
    selected, record = [], []
    for key, version, size, permitted, current in candidates:
        if not permitted:
            record.append("restricted")
            continue
        ref = key + "@" + version
        if not current:
            reason = "stale"
        elif size > budget:
            reason = "budget"
        else:
            reason = "included"
            selected.append(ref)
            budget -= size
        record.append(ref + "/" + reason)
    return record if sent == selected else ["assembly mismatch"]

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
