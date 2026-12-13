import json
import re
from pathlib import Path

A = {"N":"new","Q":"qualified","C":"closed"}
B = {10:"new",20:"qualified",90:"closed"}

def run(x, cfg):
    request = None

    def stop(status, lead=None):
        return dict(status=status, request=request, lead=lead)

    if (type(x) is not dict or set(x)!={"query","adapter","reply"}
            or x["adapter"] not in ("alpha","beta")):
        return stop("invalid")
    q = x["query"]
    if (type(q) is not dict or set(q)!={"customer_id"}
            or type(q["customer_id"]) is not str
            or not re.fullmatch("C[0-9]{2}",q["customer_id"])):
        return stop("invalid")
    key = q["customer_id"]
    if (cfg["tenant"]!="north" or type(cfg["accounts"]) is not list
            or key not in cfg["accounts"]):
        return stop("denied")

    r = x["reply"]
    alpha = x["adapter"]=="alpha"
    request = ({"workspace":"north","contact":key} if alpha else
               {"org":7,"number":int(key[1:])})
    if r is None:
        return stop("unavailable")
    field = "stage" if alpha else "phase"
    if type(r) is not dict or set(r)!=set(request)|{field}:
        return stop("malformed")
    if any(type(r[k]) is not type(v) or r[k]!=v for k,v in request.items()):
        return stop("mismatch")
    if type(r[field]) is not (str if alpha else int):
        return stop("malformed")
    mapping = A if alpha else B
    if r[field] not in mapping:
        return stop("unmapped")
    return stop("ok",{"customer_id":key,"stage":mapping[r[field]]})

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
