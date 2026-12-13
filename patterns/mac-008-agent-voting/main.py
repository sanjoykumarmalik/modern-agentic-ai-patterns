import json
from pathlib import Path
from collections import Counter


# excerpt
def vote(rows, cfg):
    hold = {"state":"review"}
    seen, tally = set(), Counter()
    if not isinstance(rows,list) or len(rows)>len(cfg["panel"]):
        return hold
    for row in rows:
        if type(row) is not list or len(row)!=2:
            return hold
        actor, label = row
        if actor not in cfg["panel"] or actor in seen:
            return hold
        seen.add(actor)
        if label == "abstain":
            continue
        if label not in cfg["labels"]:
            return hold
        tally[label] += 1
    if sum(tally.values()) < cfg["quorum"]:
        return hold
    winner, runner = sorted(cfg["labels"],key=lambda k:-tally[k])
    gap = tally[winner] - tally[runner]
    if tally[winner] < cfg["minimum"] or gap < cfg["margin"]:
        return hold
    return {"state":"suggest","label":winner,"gap":gap}
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([vote(case,cfg) for case in cases],indent=2))
