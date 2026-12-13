import json
from pathlib import Path
CFG=json.loads(Path("config.json").read_text())

def lookup(rows,tenant,node,relation,at):
    return sorted((key,target) for key,org,left,rel,target,start,end in rows
                  if (org,left,rel)==(tenant,node,relation) and start<=at<end)

# core
def chain(case,tenant,at,blocked,cap,cfg=CFG):
    if (type(at) is not int or at<0 or type(cap) is not int or not 0<=cap<=3
        or type(blocked) is not list or not all(type(k) is str for k in blocked)
        or type(case) is not str or type(tenant) is not str):
        raise ValueError("request")
    proof=[]
    node=case
    rows=[r for r in cfg["edges"] if r[0] not in blocked]
    def stop(status,result=None):
        return {"status":status,"result":result,"proof":proof}
    for relation in cfg["path"]:
        if len(proof)>=cap:
            return stop("budget")
        hits=lookup(rows,tenant,node,relation,at)
        if not hits:
            return stop("missing")
        if len({value for _,value in hits})!=1:
            return stop("ambiguous")
        key,node=hits[0]
        proof.append(key)
    return stop("resolved",node)
# core

def simulate(case):
    return chain(*case)
if __name__=="__main__":
    print(json.dumps([simulate(x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
