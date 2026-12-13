def decide(identity, requested, routes, remaining, seen):
    tenant, operation, key, fingerprint = requested
    if identity != tenant or operation not in routes:
        return "deny"
    if key in seen:
        return "resume" if seen[key] == fingerprint else "conflict"
    if remaining < 1:
        return "busy"
    return "pin " + routes[operation]

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
