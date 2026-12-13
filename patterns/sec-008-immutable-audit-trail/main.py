"""Tamper evidence with an independently supplied checkpoint, no retention service."""
import hashlib,json
from pathlib import Path

# excerpt
def digest(obj):
    raw=json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()

def build(events,cfg):
    head=digest(cfg)
    seen=set()
    rows=[]
    for i,event in enumerate(events,1):
        if (type(event) is not list or len(event)!=4
                or any(type(x) is not str or not x for x in event)
                or event[0] in seen):
            raise ValueError("invalid receipt")
        seen.add(event[0])
        row={"seq":i,"previous":head,"event":event.copy()}
        head=digest(row)
        rows.append(row)
    return rows,{"count":len(rows),"head":head}

def verify(rows,anchor,cfg):
    try:
        rebuilt,end=build([r["event"] for r in rows],cfg)
        return digest(rows)==digest(rebuilt) and digest(end)==digest(anchor)
    except (KeyError,TypeError,ValueError):
        return False
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())

def replay(events,cfg):
    rows,anchor=build(events,cfg)
    changed=[e.copy() for e in events]
    changed[1][2]="declined"
    rewritten,_=build(changed,cfg)
    variants={"original":rows,"truncated":rows[:-1],"swapped":rows[::-1],
              "rewritten":rewritten,"duplicated":rows+[rows[-1]],"empty":[]}
    return {"anchor":anchor,"checks":{k:verify(v,anchor,cfg) for k,v in variants.items()}}

if __name__=="__main__":
    print(json.dumps(replay(load("cases"),load("config")),indent=2))
