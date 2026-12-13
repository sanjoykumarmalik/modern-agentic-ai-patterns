"""Two-dimensional synthetic vectors. No embedding provider required."""
import json,math
from pathlib import Path

# excerpt
def unit(v):
    if (type(v) is not list or len(v)!=2
        or any(type(x) not in (int,float) or not -1<=x<=1 for x in v)):
        return None
    length=math.hypot(*v)
    return [x/length for x in v] if length>=1e-10 else None

def lookup(row,cfg):
    scope,rev,now,intent,vector=row
    miss={"route":"miss"}
    query=unit(vector)
    if (not query or any(type(x) is not int or x<0 for x in (rev,now))
        or intent not in ("opened","unused")):
        return miss
    answers=set()
    for e in cfg["entries"]:
        if e["scope"]!=scope or e["revision"]!=rev or now>=e["until"]:
            continue
        if e["intent"]!=intent:
            continue
        v=unit(e["vector"])
        if v and sum(x*y for x,y in zip(query,v))>=cfg["threshold"]:
            answers.add(e["answer"])
    if len(answers)!=1:
        return miss
    return {"route":"hit","answer":answers.pop()}
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps([lookup(r,load("config")) for r in load("cases")],indent=2))
