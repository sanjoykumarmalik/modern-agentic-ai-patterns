def decide(bids, minimum, maker, checker, approved):
    eligible = [(cost, name) for name, cost, timely, valid in bids if timely and valid]
    if len({name for _,name in eligible}) < minimum:
        return "review competition"
    if not maker or not checker or maker == checker:
        return "separate reviewer"
    ranked = sorted(eligible)
    if len(ranked)>1 and ranked[0][0] == ranked[1][0]:
        return "review tie"
    winner = ranked[0][1]
    return "submit " + winner if approved == winner else "refresh approval"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
