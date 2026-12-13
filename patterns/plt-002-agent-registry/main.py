def decide(entries, region, major):
    eligible = [version for version, area, api, owner, live in entries
                if area == region and api == major and owner and live]
    if len(eligible) != len(set(eligible)):
        return "conflict"
    return max(eligible) if eligible else "unavailable"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
