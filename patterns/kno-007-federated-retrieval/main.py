import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
CFG=json.loads(Path("config.json").read_text())
SOURCES=CFG["required"]+CFG["optional"]

def adapter(name,mode):
    if mode=="timeout":
        raise TimeoutError
    if mode in ("empty","denied"):
        return mode,None
    if mode not in ("ok","foreign","stale"):
        raise ValueError("adapter mode")
    return "ok",["south" if mode=="foreign" else "north",
                 "D",3 if mode=="stale" else 4,CFG["facts"][name],"17"]

# core
def merge(replies,scope):
    found={}
    for source in SOURCES:
        status,row=replies.get(source,("timeout",None))
        if status!="ok":
            continue
        if (type(row) is not list or len(row)!=5 or row[:3]!=scope
            or row[3]!=CFG["facts"][source] or type(row[4]) is not str
            or not row[4].isalnum()):
            return {"state":"blocked","citations":[]}
        found[source]=source+"/"+row[4]
    if any(s not in found for s in CFG["required"]):
        return {"state":"incomplete","citations":[]}
    return {"state":"complete" if len(found)==len(SOURCES) else "limited",
            "citations":sorted(found.values())}
# core

def simulate(case):
    modes,allowed=case
    if (type(modes) is not list or len(modes)!=3 or type(allowed) is not list
        or any(s not in SOURCES for s in allowed)):
        raise ValueError("request")
    replies={}
    with ThreadPoolExecutor(max_workers=3) as pool:
        pending={pool.submit(adapter,s,m):s for s,m in zip(SOURCES,modes)
                 if s in allowed}
        for job in as_completed(pending):
            try:
                replies[pending[job]]=job.result()
            except TimeoutError:
                replies[pending[job]]=("timeout",None)
    return merge(replies,["north","D",4])

if __name__=="__main__":
    print(json.dumps([simulate(x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
