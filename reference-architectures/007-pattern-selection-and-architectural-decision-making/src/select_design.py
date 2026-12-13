import json
from pathlib import Path
from math import isfinite, isclose

PROFILES = {"balanced": (0.5,0.2,0.2,0.1), "quality": (0.8,0.1,0.05,0.05),
            "economy": (0.25,0.15,0.45,0.15)}


def options():
    return json.loads((Path(__file__).resolve().parents[1]/"examples/options.json").read_text())


def exclude(row):
    if row.get("eligible") is not True:
        return "unverified scope" if row.get("eligible") is None else "scope denied"
    for key in ("false","quality","p95","cost","owners"):
        value=row.get(key)
        if type(value) not in (int,float) or not isfinite(value) or value<0:
            return "invalid "+key
    if row["false"]!=0:
        return "false confirmation"
    if not 90<=row["quality"]<=100:
        return "quality"
    if row["p95"]>1800:
        return "latency"
    if row["cost"]>0.16:
        return "cost"
    if type(row["owners"]) is not int or row["owners"]<1:
        return "owners"
    return ""


def utility(row):
    if exclude(row):
        raise ValueError("ineligible design")
    raw=((row["quality"]-90)/10,(1800-row["p95"])/1200,
         (0.16-row["cost"])/0.10,(3-row["owners"])/2)
    return tuple(max(0,min(1,v)) for v in raw)


def rank(rows,weights):
    if (len(weights)!=4 or any(not isfinite(w) or w<0 for w in weights)
            or not isclose(sum(weights),1)):
        raise ValueError("invalid weights")
    scores=[]
    for row in rows:
        if not exclude(row):
            scores.append((row["name"],100*sum(a*b for a,b in zip(utility(row),weights))))
    return sorted(scores,key=lambda x:-x[1])


if __name__=="__main__":
    for row in options():
        if exclude(row):
            print(row["name"],exclude(row))
    for name,w in PROFILES.items():
        print(name,[(n,round(s,2)) for n,s in rank(options(),w)])
