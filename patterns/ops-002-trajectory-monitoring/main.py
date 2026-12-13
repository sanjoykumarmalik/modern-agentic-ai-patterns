"""Closed-window replay of a single serialized decision stream."""
import json
from pathlib import Path

# excerpt
def inspect(events,cfg):
    state,reads="start",0
    edges={"start":{"open":"active"},
           "active":{"read":"loaded","refer":"referred"},
           "loaded":{"read":"loaded","check":"checked","refer":"referred"},
           "checked":{"reply":"answered","refer":"referred"}}
    for i,(seq,action) in enumerate(events,1):
        if type(seq) is not int or seq!=i:
            return {"result":"gap","at":i}
        if type(action) is not str or action not in edges.get(state,{}):
            return {"result":"unexpected","at":i}
        if action=="read":
            reads+=1
            if reads>cfg["max_reads"]:
                return {"result":"bound","at":i}
        state=edges[state][action]
    if state in ("answered","referred"):
        return {"result":state,"reads":reads}
    return {"result":"incomplete","reads":reads}
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps([inspect(x,load("config")) for x in load("cases")],indent=2))
