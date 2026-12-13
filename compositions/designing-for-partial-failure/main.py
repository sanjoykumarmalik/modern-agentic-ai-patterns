def decide(effect, state, safe_repeat, abandoned):
    if state == "unknown":
        return "reconcile"
    if state == "committed":
        if not abandoned:
            return "record receipt"
        return "release hold" if effect == "hold" else "manual remedy"
    if state == "absent" and not abandoned and safe_repeat:
        return "retry same key"
    return "stop"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
