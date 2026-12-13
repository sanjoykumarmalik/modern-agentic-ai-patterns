import json
from pathlib import Path


def local(team, needs, rule):
    if not isinstance(needs,list) or not 1 <= len(needs) <= 4:
        raise ValueError("size")
    if any(type(x) is not str or x not in rule["roles"] for x in needs):
        raise ValueError("role")
    if len(set(needs)) != len(needs):
        raise ValueError("duplicate")
    costs = [rule["roles"][x] for x in needs]
    if any(type(c) is not int or c < 1 for c in costs):
        raise ValueError("cost")
    total = sum(costs)
    if total > rule["quota"]:
        raise ValueError("quota")
    return {"team":team,"units":total,"jobs":len(needs)}


# excerpt
def admit(request, cfg):
    teams = cfg["teams"]
    if not isinstance(request,dict) or not request or not request.keys() <= teams.keys():
        return {"state":"hold"}
    try:
        plans = [local(t,request[t],teams[t]) for t in sorted(request)]
    except ValueError:
        return {"state":"hold"}
    total = sum(p["units"] for p in plans)
    if total > cfg["budget"]:
        return {"state":"hold"}
    return {"state":"reserved","units":total,"teams":plans}
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([admit(case,cfg) for case in cases],indent=2))
