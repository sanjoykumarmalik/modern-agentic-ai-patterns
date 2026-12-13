import json

FIELDS = ("impact","cause","recovery")

def source(packet):
    if type(packet) is not dict or not 1 <= len(packet) <= 30:
        raise ValueError("packet")
    for key, pair in packet.items():
        if (type(key) is not str or not key or type(pair) is not list
            or len(pair)!=2 or pair[0] not in FIELDS
            or type(pair[1]) is not str or not pair[1].strip()):
            raise ValueError("bad source")
    return packet

# excerpt
def compose(packet, ops, limit):
    if type(limit) is not int or not 1 <= limit <= 20:
        raise ValueError("limit")
    if type(ops) is not list or not ops:
        raise ValueError("operations")
    nodes, used = {}, set()
    for op in ops[:limit]:
        if type(op) is not dict or set(op) != {"id","parents","refs"}:
            raise ValueError("operation")
        key, parents, refs = op["id"], op["parents"], op["refs"]
        if type(key) is not str or not key or key in nodes:
            raise ValueError("id")
        if (type(parents) is not list or len(parents)>limit
            or any(type(p) is not str or p not in nodes for p in parents)
            or len(set(parents)) != len(parents)):
            raise ValueError("parent")
        if (type(refs) is not list or len(refs)>30
            or any(type(r) is not str or r not in packet for r in refs)):
            raise ValueError("reference")
        if parents and (len(parents)<2 or refs):
            raise ValueError("merge")
        nodes[key] = sorted(set(refs).union(*(nodes[p] for p in parents)))
        used.update(parents)
    if len(ops)>limit:
        return {"status":"budget","nodes":nodes}
    sinks = set(nodes)-used
    if len(sinks)!=1:
        raise ValueError("unmerged branches")
    groups = {}
    for ref in nodes[sinks.pop()]:
        field, value = packet[ref]
        groups.setdefault(field, {}).setdefault(value, []).append(ref)
    conflicts = sorted(k for k, values in groups.items() if len(values)>1)
    missing = sorted(set(FIELDS)-groups.keys())
    status = "conflict" if conflicts else "partial" if missing else "ready"
    return dict(nodes=nodes, groups=groups, conflicts=conflicts,
                missing=missing, status=status)
# end

def run(case, cfg):
    packet = source(case["packet"])
    result = compose(packet,case["ops"],cfg["limit"])
    if result["status"] != "budget":
        seen = {r for group in result["groups"].values()
                for refs in group.values() for r in refs}
        result["omitted"] = sorted(set(packet)-seen)
        if result["omitted"] and result["status"] == "ready":
            result["status"] = "review"
    return result

if __name__ == "__main__":
    import sys
    from pathlib import Path
    path = Path(sys.argv[1] if len(sys.argv)>1 else "examples/input.json")
    data = json.loads(path.read_text())
    settings = json.loads(Path("config.json").read_text())
    print(json.dumps([run(case, settings) for case in data], indent=2, sort_keys=True))
