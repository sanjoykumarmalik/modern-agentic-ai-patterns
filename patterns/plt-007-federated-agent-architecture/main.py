def decide(path, target, delegated, local, required, hops):
    if target in path or hops <= 0:
        return "stop delegation"
    scope = set(delegated) & set(local)
    if not required or not set(required) <= scope:
        return "decline"
    return [target, sorted(set(required)), hops - 1]

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
