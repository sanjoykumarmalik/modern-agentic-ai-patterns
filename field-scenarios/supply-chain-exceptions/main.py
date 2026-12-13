def decide(generation, latest, demand, available, holds, replacement):
    if generation != latest:
        return "refresh"
    if available < demand:
        return "replan"
    if replacement not in holds or holds[replacement] != generation:
        return "confirm replacement"
    return sorted(k for k, v in holds.items() if v < generation)

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
