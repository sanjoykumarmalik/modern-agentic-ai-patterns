"""Simulated whitespace units, fixed expiry, no live model or token counts."""
import json
from pathlib import Path

# excerpt
class Meter:
    def __init__(self,cfg):
        self.cfg,self.until,self.clock=cfg,{},-1

    def invoke(self,row):
        now,scope,model,prefix,question=row
        if (type(now) is not int or now<0 or now<self.clock
            or any(type(x) is not str or not x.strip() for x in row[1:])):
            raise ValueError("invalid request")
        self.clock=now
        cfg=self.cfg
        key=(scope,model,prefix)
        n,m=len(prefix.split()),len(question.split())
        if n<cfg["minimum"]:
            mode="regular"
        elif now<self.until.get(key,0):
            mode="read"
        else:
            self.until[key]=now+cfg["ttl"]
            mode="write"
        charge=n*cfg[mode]+m*cfg["regular"]+cfg["output"]
        return dict(mode=mode,charge=charge,calls=1,
                    baseline=(n+m)*cfg["regular"]+cfg["output"])
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    meter=Meter(load("config"))
    print(json.dumps([meter.invoke(row) for row in load("cases")],indent=2))
