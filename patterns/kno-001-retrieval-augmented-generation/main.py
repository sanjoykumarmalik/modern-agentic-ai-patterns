import json,re
from pathlib import Path
CFG=json.loads(Path("config.json").read_text())

def tokens(s):
    return set(re.findall("[a-z]+",s.lower()))-{"are","for","is","the","a","do","does"}

# core
def retrieve(query, scope, day, cfg):
    tenant, role, category = scope
    hits=[]
    for key, org, audience, start, end, tag, text in cfg["corpus"]:
        if (org, audience, tag)!=(tenant,role,category) or not start<=day<end:
            continue
        score=len(tokens(query)&tokens(text))
        if score:
            hits.append((-score,key,text))
    hits.sort()
    return [(key,text) for _,key,text in hits[:cfg["limit"]]]

def generate(hits):
    if len(hits)!=1:
        return {"status":"review" if hits else "abstain"}
    key,text=hits[0]
    return {"status":"answer","claim":text,"cite":key}

def verify(candidate,hits):
    if len(hits)!=1:
        return candidate==generate(hits)
    key,text=hits[0]
    return candidate=={"status":"answer","claim":text,"cite":key}
# core

def answer(case):
    tenant,role,category,day,query=case
    if (type(day) is not int or day<0 or type(query) is not str or
        not 0<len(query)<=240 or any(type(x) is not str for x in case[:3])):
        raise ValueError("input")
    if (category not in tokens(query) or "delivery" not in tokens(query)
        or tokens(query)-{category,"delivery","reports","report","expedited",
                           "qualify","eligible","can","use","which"}):
        return {"status":"abstain"}
    hits=retrieve(query,(tenant,role,category),day,CFG)
    result=generate(hits)
    if not verify(result,hits):
        return {"status":"review"}
    return result

if __name__=="__main__":
    print(json.dumps([answer(c) for c in json.loads(
        Path("cases.json").read_text())],indent=2))
