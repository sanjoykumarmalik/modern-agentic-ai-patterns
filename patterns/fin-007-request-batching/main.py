"""Logical ticks and per-scope bins. Only one model and format in this lab."""
import json
from pathlib import Path

# excerpt
def batches(rows,cfg):
    bins,seen,out={},set(),[]
    clock=-1
    def flush(scope,tick,reason):
        b=bins.pop(scope)
        out.append([tick,scope,b["ids"],reason])
    for now,scope,key,size in rows:
        if (type(now) is not int or now<0 or now<clock
            or type(size) is not int or size<1):
            raise ValueError("bad time or size")
        clock=now
        for s in list(bins):
            due=bins[s]["due"]
            if due<=now:
                flush(s,due,"timer")
        if (scope,key) in seen:
            out.append([now,scope,[key],"duplicate"])
            continue
        seen.add((scope,key))
        if size>cfg["units"]:
            out.append([now,scope,[key],"oversize"])
            continue
        if scope in bins and bins[scope]["used"]+size>cfg["units"]:
            flush(scope,now,"capacity")
        b=bins.setdefault(scope,dict(due=now+cfg["wait"],ids=[],used=0))
        b["ids"].append(key)
        b["used"]+=size
        if len(b["ids"])==cfg["count"] or b["used"]==cfg["units"]:
            flush(scope,now,"full")
    for s in list(bins):
        flush(s,bins[s]["due"],"timer")
    return sorted(out,key=lambda x:x[0])
# excerpt

def reconcile(ids,pairs):
    expected=set(ids)
    found={}
    for key,value in pairs:
        if key not in expected or key in found:
            raise ValueError("unexpected result")
        found[key]=value
    return [(key,found.get(key)) for key in ids]

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps(batches(load("cases"),load("config")),indent=2))
