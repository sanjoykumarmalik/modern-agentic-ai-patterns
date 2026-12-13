def decide(kind, allowed, age, ttl, revision_ok):
    if not allowed:
        return "omit"
    if kind == "stock":
        return "live read"
    if kind == "policy":
        return "cite" if revision_ok and 0 <= age < ttl else "retrieve"
    if kind == "preference" and 0 <= age < ttl:
        return "remember"
    return "discard"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
