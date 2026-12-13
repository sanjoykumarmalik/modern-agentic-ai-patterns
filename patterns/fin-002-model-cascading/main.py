"""Two frozen model responses and a literal evidence check."""
import json
from pathlib import Path

# excerpt
def cascade(row,cfg):
    clause,first,second,allowed,units,ms=row
    def result(route,calls,answer=None):
        cost=sum([cfg["first"],cfg["second"]][:calls])
        return dict(route=route,calls=calls,units=cost,answer=answer)
    if type(clause) is not str or not clause.strip():
        return result("review",0)
    if any(type(v) is not int or v<0 for v in [ms,units]):
        return result("invalid",0)
    if units<cfg["first"] or ms<cfg["first_ms"]:
        return result("budget",0)
    def valid(x):
        return x in ("net 30","net 60","net 90") and x in clause.split(" or ")
    if first is None:
        return result("unavailable",1)
    if valid(first):
        return result("first",1,first)
    if allowed is not True:
        return result("restricted",1)
    if units-cfg["first"]<cfg["second"] or ms-cfg["first_ms"]<cfg["second_ms"]:
        return result("budget",1)
    if valid(second):
        return result("second",2,second)
    return result("review",2)
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps([cascade(x,load("config")) for x in load("cases")],indent=2))

def strict(row,cfg):
    if isinstance(row[0],str) and " or " in row[0]:
        return {"route":"review","answer":None,"units":0,"calls":0}
    return cascade(row,cfg)
