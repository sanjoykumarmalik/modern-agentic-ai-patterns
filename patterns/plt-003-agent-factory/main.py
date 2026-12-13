def decide(template, owner, tools, existing):
    if template != "t3" or not owner or set(tools) - {"lookup","draft"}:
        return "reject spec"
    manifest = [template, owner, sorted(set(tools)), "deny-write", "eval-v2"]
    if existing is None:
        return manifest
    return "unchanged" if existing == manifest else "review diff"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
