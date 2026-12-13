"""Rank a fixed set of approved alternatives in synthetic units."""
import json
from pathlib import Path

# excerpt
def choose(row,plans):
    if type(row) is not list or len(row)!=5:
        return {"plan":"invalid"}
    probability,cap,deadline,floor,can_lookup=row
    if (any(type(x) is not int or x<0 for x in row[:4])
        or type(can_lookup) is not bool or probability>100 or floor>100):
        return {"plan":"invalid"}
    choices=[]
    for name,p in plans.items():
        if name=="lookup" and not can_lookup:
            continue
        reserve=p["base"]+p["exception"]
        if reserve>cap or p["max_ms"]>deadline or p["score"]<floor:
            continue
        expected=100*p["base"]+probability*p["exception"]
        choices.append((expected,reserve,name))
    if not choices:
        return {"plan":"hold"}
    expected,reserve,name=min(choices)
    return {"plan":name,"expected_hundredths":expected,"reserve":reserve}
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps([choose(x,load("config")) for x in load("cases")],indent=2))
