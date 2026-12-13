from collections import deque
import json
from pathlib import Path


class Desk:
    def __init__(self,cfg):
        self.cfg=cfg
        self.jobs={}
        self.q=deque()

    def submit(self,key,case):
        if key in self.jobs:
            if self.jobs[key]["case"] != case:
                raise ValueError("key reused")
            return key
        if len(self.q)>=self.cfg["capacity"]:
            raise OverflowError("queue full")
        self.jobs[key]=dict(case=case,state="queued",attempts=0)
        self.q.append(key)
        return key

    def poll(self,key,tenant):
        if tenant!=self.cfg["tenant"] or key not in self.jobs:
            return "unavailable"
        return self.jobs[key]["state"]

    def cancel(self,key):
        job=self.jobs[key]
        if job["state"]=="queued":
            job["state"]="cancelled"
            self.q.remove(key)

    # excerpt
    def work(self,fail=False):
        if not self.q:
            return "idle"
        key=self.q.popleft()
        job=self.jobs[key]
        job["attempts"]+=1
        if fail and job["attempts"] < self.cfg["attempts"]:
            self.q.append(key)
        elif fail:
            job["state"]="failed"
        else:
            job["state"]="done"
            job["result"]="packet-"+job["case"]
        return job["state"]
    # excerpt


def run(ops,cfg):
    d=Desk(cfg)
    history=[]
    for op in ops:
        if op=="submit":
            history.append(d.submit("J1","I42"))
        elif op=="poll":
            history.append(d.poll("J1","north"))
        elif op=="cancel":
            d.cancel("J1")
            history.append(d.poll("J1","north"))
        elif op in ("work","fail"):
            history.append(d.work(op=="fail"))
        else:
            raise ValueError("operation")
    return history


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    print(json.dumps([run(ops,cfg) for ops in json.loads(Path("cases.json").read_text())],indent=2))
