def decide(direct, units, pool):
    keys = sorted(direct)
    if set(keys) != set(units) or any(type(x) != int or x < 0
        for x in [pool, *direct.values(), *units.values()]):
        return "quarantine"
    total = sum(units.values())
    if not total:
        return {"owners": direct, "unallocated": pool}
    parts = {k: divmod(pool * units[k], total) for k in keys}
    cost = {k: direct[k] + parts[k][0] for k in keys}
    left = pool - sum(p[0] for p in parts.values())
    for k in sorted(keys, key=lambda k: (-parts[k][1], k))[:left]:
        cost[k] += 1
    return {"owners": cost, "unallocated": 0}

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
