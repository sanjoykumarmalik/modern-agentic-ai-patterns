"""Offline task routing with fictitious profile data."""
import json
from pathlib import Path

# excerpt
def route(row, profiles):
    if type(row) is not list or len(row)!=6:
        return {"route":"invalid"}
    task,tier,size,floor,ms,units=row
    if (any(type(x) is not str or not x for x in row[:2])
        or any(type(x) is not int or x<0 for x in row[2:])
        or not size or floor>100):
        return {"route":"invalid"}
    feasible=[]
    for name,p in profiles.items():
        score=p["scores"].get(task)
        if (tier in p["tiers"] and score is not None and score>=floor
            and size<=p["limit"] and p["ms"]<=ms and p["units"]<=units):
            feasible.append((p["units"],p["ms"],name))
    if not feasible:
        return {"route":"hold"}
    charge,delay,name=min(feasible)
    return {"route":name,"units":charge,"ms":delay}
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps([route(r,load("config")) for r in load("cases")],indent=2))
