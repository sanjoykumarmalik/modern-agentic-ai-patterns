import json
import re
from pathlib import Path

# enabled, effect, normalized terms
TOOLS = {
    "order.read": (True,"read",{"order","status","purchase"}),
    "parcel.read": (True,"read",{"parcel","status","tracking"}),
    "invoice.read": (True,"read",{"invoice","amount","purchase"}),
    "order.cancel": (True,"write",{"order","cancel","status"}),
    "legacy.read": (False,"read",{"order","status","tracking"}),
    "private.read": (True,"read",{"order","status","tracking"}),
}

def run(x, cfg):
    cap, grants = cfg["limit"], cfg["permitted"]
    if (type(cap) is not int or not 1 <= cap <= 10 or type(grants) is not list
            or any(type(k) is not str or k not in TOOLS for k in grants)):
        raise ValueError("invalid policy")
    shortlist = []

    def stop(reason, chosen=None):
        return dict(status=reason, shortlist=shortlist, chosen=chosen)

    if (type(x) is not dict or set(x) != {"terms","pick"}
            or type(x["terms"]) is not list or not 1 <= len(x["terms"]) <= 12
            or any(type(t) is not str or not re.fullmatch("[a-z]{1,24}",t)
                   for t in x["terms"]) or len(set(x["terms"]))!=len(x["terms"])):
        return stop("invalid")
    query = set(x["terms"])
    ranked = []
    for key in set(grants):
        enabled, effect, tags = TOOLS[key]
        if not enabled or effect != "read":
            continue
        score = len(query & tags)
        if score:
            ranked.append((-score,key))
    ranked.sort()
    if not ranked:
        return stop("none")
    if len(ranked)>cap and ranked[cap-1][0]==ranked[cap][0]:
        return stop("ambiguous")
    shortlist.extend(key for _,key in ranked[:cap])
    if x["pick"] is None:
        return stop("review")
    if x["pick"] not in shortlist:
        return stop("rejected")
    return stop("proposed",x["pick"])

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
