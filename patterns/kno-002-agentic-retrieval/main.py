import json,re
from pathlib import Path
CFG=json.loads(Path("config.json").read_text())

def lookup(key, tenant, cfg, down):
    if key==down:
        raise TimeoutError
    row=cfg["records"].get(key)
    return row[1:] if row and row[0]==tenant else None

# core
def investigate(case, tenant, budget, down="", cfg=CFG):
    if (type(case) is not str or not re.fullmatch("R[0-9]+",case)
        or type(budget) is not int or not 0<=budget<=cfg["max_calls"]):
        raise ValueError("invalid case or budget")
    key="case/"+case
    trace=[]
    def stop(status, fact=None):
        return dict(status=status, fact=fact, calls=len(trace), trace=trace)
    while True:
        if (type(key) is not str or not re.fullmatch("[a-z]+/[A-Z][0-9]+",key)
            or key.split("/")[0] not in cfg["sources"]):
            return stop("blocked")
        if key in trace:
            return stop("cycle")
        if len(trace)>=budget:
            return stop("budget")
        trace.append(key)
        try:
            row=lookup(key,tenant,cfg,down)
        except TimeoutError:
            return stop("unavailable")
        if not row:
            return stop("unresolved")
        kind,value=row
        if kind=="fact" and value in ("standard","supervisor"):
            return stop("supported",value)
        if kind!="refer":
            return stop("review")
        key=value
# core

if __name__=="__main__":
    print(json.dumps([investigate(*x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
