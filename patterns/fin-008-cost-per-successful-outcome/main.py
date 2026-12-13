"""Synthetic matched cohorts. Money in integer cents, exact ratios."""
import json
from fractions import Fraction
from pathlib import Path

# excerpt
def report(rows,overheads):
    groups={k:{} for k in overheads}
    if any(type(x) is not int or x<0 for x in overheads.values()):
        raise ValueError("overhead")
    for policy,key,machine,review,retry,state in rows:
        if (policy not in groups or type(key) is not str or not key
            or any(type(x) is not int or x<0 for x in [machine,review,retry])
            or state not in ("success","failed","reopened","pending")):
            raise ValueError("invalid case")
        entry=(machine,review,retry,state)
        if groups[policy].setdefault(key,entry)!=entry:
            raise ValueError("conflicting case")
    if len({frozenset(g) for g in groups.values()})!=1:
        raise ValueError("unmatched cohorts")
    result={}
    for policy,g in groups.items():
        total=overheads[policy]+sum(sum(x[:3]) for x in g.values())
        wins=sum(x[3]=="success" for x in g.values())
        pending=sum(x[3]=="pending" for x in g.values())
        result[policy]=dict(cents=total,cases=len(g),verified=wins,
            pending=pending,ratio=str(Fraction(total,wins)) if wins else None)
    return result
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps(report(load("cases"),load("config")),indent=2))
