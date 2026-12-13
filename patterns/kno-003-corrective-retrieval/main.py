import json
from pathlib import Path
CFG=json.loads(Path("config.json").read_text())

def grade(ids,cfg):
    if (type(ids) is not list or len(ids)>8 or
        any(type(x) is not str or x not in cfg["records"] for x in ids)):
        raise ValueError("packet")
    rows=[cfg["records"][x] for x in ids]
    if any(r[0]!=cfg["target"][0] for r in rows):
        return "blocked",None
    good=[r for r in rows if r[:3]==cfg["target"]]
    if not good:
        return "miss",None
    if any(len({r[i] for r in good if r[i]})>1 for i in [3,4]):
        return "conflict",None
    for x in sorted(ids):
        r=cfg["records"][x]
        if r[:3]==cfg["target"] and r[3] in ("supervisor","manager") and r[4]=="before_release":
            return "ready",x
    return "partial",None

# core
def correct(initial, read, budget, cfg=CFG):
    if type(budget) is not int or budget not in cfg["limits"]:
        raise ValueError("budget")
    state,cite=grade(initial,cfg)
    trace=[state]
    if state in ("miss","partial") and budget:
        route="registry" if state=="miss" else "parent"
        trace.append(route)
        try:
            fresh=read(route)
        except TimeoutError:
            return dict(trace=trace+["timeout"],cite=None)
        state,cite=grade(fresh,cfg)
        if state=="ready":
            previous=[cfg["records"][x] for x in initial]
            row=cfg["records"][cite]
            if any(r[:3]==row[:3] and any(r[i] and r[i]!=row[i]
                   for i in (3,4)) for r in previous):
                state,cite="conflict",None
        trace.append(state)
    return dict(trace=trace,cite=cite)
# core

def simulate(case):
    initial,sources,budget=case
    def read(route):
        if sources.get(route) is None:
            raise TimeoutError
        return sources[route]
    return correct(initial,read,budget)

if __name__=="__main__":
    print(json.dumps([simulate(x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
