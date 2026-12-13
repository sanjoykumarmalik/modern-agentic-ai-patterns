"""Simulate an authenticated work queue with one read role per session."""
import json
from pathlib import Path

# excerpt
def lookup(job, cfg, cache):
    def hold():
        return {"route":"hold"}
    if type(job) is not list or len(job)!=4:
        return hold()
    session, claimed, epoch, key = job
    if any(type(x) is not str or not x for x in (session,claimed,key)):
        return hold()
    if type(epoch) is not int:
        return hold()
    binding = cfg["members"].get(session)
    if binding != [claimed,epoch]:
        return hold()
    tenant = binding[0]
    scope = (tenant,session,epoch,key)
    if scope in cache:
        tag, value = cache[scope]
        if tag != scope:
            return hold()
        return {"route":"hit","value":value}
    value = cfg["records"].get(tenant,{}).get(key)
    if value is None:
        return hold()
    cache[scope] = (scope,value)
    return {"route":"read","value":value}
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    cfg,cache=load("config"),{}
    print(json.dumps([lookup(job,cfg,cache) for job in load("cases")],indent=2))
