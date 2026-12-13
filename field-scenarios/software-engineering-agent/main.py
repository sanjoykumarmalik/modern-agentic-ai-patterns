def decide(base, head, paths, isolated, tests, verified_digest, patch):
    if base != head:
        return "rebase and retest"
    if not isolated or not paths or set(paths) - {"format.py","test_format.py"}:
        return "block scope"
    if not tests or not all(tests) or not patch or verified_digest != patch:
        return "retest"
    return "open review"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
