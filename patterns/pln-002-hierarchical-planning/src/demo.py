import json
from pathlib import Path

METHODS = {"local": ("inspect", "preview", "compare"),
           "legacy": ("inspect", "map_groups", "preview", "compare")}

def run(x, cfg):
    def reject(reason="invalid"):
        return dict(status=reason, leaves=[], open=[])

    limit = cfg["limit"]
    if type(limit) is not int or limit < 1:
        raise ValueError("invalid limit")
    if type(x) is not dict or set(x) != {"manifest", "passed"}:
        return reject()
    manifest, passed = x["manifest"], x["passed"]
    if type(manifest) is not list or not 1 <= len(manifest) <= 8:
        return reject()
    branches = {}
    for row in manifest:
        if type(row) is not list or len(row) != 2:
            return reject()
        w, method = row
        if (type(w) is not str or len(w) != 1 or not "A" <= w <= "Z"
                or w in branches or type(method) is not str or method not in METHODS):
            return reject()
        branches[w] = [w + "/" + op for op in METHODS[method]]
    leaves = [key for branch in branches.values() for key in branch]
    if len(leaves) > limit:
        return reject("limit")
    if (type(passed) is not list or len(passed) > len(leaves)
            or any(type(k) is not str or k not in leaves for k in passed)
            or len(set(passed)) != len(passed)):
        return reject()
    receipts = set(passed)
    pending = [w for w, keys in branches.items() if not receipts.issuperset(keys)]
    return dict(status="blocked" if pending else "complete",
                leaves=leaves, open=pending)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
