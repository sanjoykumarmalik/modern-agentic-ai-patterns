import json,math
from pathlib import Path
CFG=json.loads(Path("config.json").read_text())

def probability(pair):
    if (type(pair) is not list or len(pair)!=2 or
        any(type(v) not in (float,int) or not 0<=v<=1 or
            not math.isfinite(v) for v in pair)
        or not 0<sum(pair)<=1.00000001):
        raise ValueError("invalid mass")
    return pair[0]/sum(pair)

# core
def decide(masses, required, budget, retrieve, cfg=CFG):
    score=probability(masses)
    if type(required) is not bool or type(budget) is not int or budget not in (0,1):
        raise ValueError("policy")
    if not required and score<cfg["threshold"]:
        return ["skip",None]
    if not budget:
        return ["budget",None]
    rows=retrieve()
    if type(rows) is not list or not 1<=len(rows)<=cfg["max_candidates"]:
        return ["review",None]
    eligible=[]
    for row in rows:
        if type(row) is not list or len(row)!=5:
            raise ValueError("candidate")
        key,claim,rel,support,utility=row
        if (type(key) is not str or key not in cfg["approved"]
            or type(claim) is not str or type(rel) is not bool
            or support not in ("full","partial","none")
            or type(utility) is not int or not 1<=utility<=5):
            raise ValueError("signal")
        if rel and support=="full" and cfg["approved"][key]==claim:
            eligible.append((-utility,key,claim))
    if len({e[2] for e in eligible})!=1:
        return ["review",None]
    return ["select",min(eligible)[1]]
# core

def simulate(case):
    masses,required,budget,rows=case
    return decide(masses,required,budget,lambda:rows)
if __name__=="__main__":
    print(json.dumps([simulate(x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
