"""Offline single-process reference model, not an identity provider."""
from dataclasses import dataclass
from pathlib import Path
import json


@dataclass(frozen=True)
class Release:
    version: str
    prompt: str
    tools: tuple[str, ...]
    limit: int


@dataclass(frozen=True)
class Run:
    tenant: str
    actor: str
    agent: str
    release: Release


class Fleet:
    def __init__(self):
        self.active={}
        self.runs={}
        self.grants=set()
        self.disabled=set()
        self.used={}
        self.events=[]

    def publish(self, tenant, agent, release):
        self.active[tenant,agent]=release

    def admit(self, tenant, actor, agent, key):
        # Trusted tenant and actor from an upstream identity boundary.
        r=self.active.get((tenant,agent))
        if not r or (tenant,actor,agent,"run") not in self.grants or (tenant,agent) in self.disabled:
            raise PermissionError("admission denied")
        if (tenant,key) in self.runs:
            raise ValueError("run already exists")
        self.runs[tenant,key]=Run(tenant,actor,agent,r)
        self.used[tenant,key]=0

    def invoke(self, tenant, actor, key, tool):
        run=self.runs.get((tenant,key))
        if not run or run.actor!=actor:
            raise PermissionError("scope denied")
        r=run.release
        scope=(tenant,actor,run.agent)
        if (tenant,run.agent) in self.disabled:
            verdict="stopped"
        elif tool not in r.tools or (*scope,"run") not in self.grants or (*scope,tool) not in self.grants:
            verdict="denied"
        elif self.used[tenant,key]>=r.limit:
            verdict="budget"
        else:
            self.used[tenant,key]+=1
            verdict="admitted"
        self.events.append((tenant,key,r.version,tool,verdict))
        return verdict


def setup():
    data=json.loads((Path(__file__).resolve().parents[1]/"examples/releases.json").read_text())
    a,b=[Release(x["version"],x["prompt"],tuple(x["tools"]),x["limit"]) for x in data]
    f=Fleet()
    for tenant,actor in (("T7","desk7"),("T8","desk8")):
        f.publish(tenant,"scheduler",a)
        for action in ("run","lookup"):
            f.grants.add((tenant,actor,"scheduler",action))
    return f,a,b


def demo():
    f,a,b=setup()
    f.admit("T7","desk7","scheduler","R1")
    f.admit("T8","desk8","scheduler","R1")
    f.publish("T7","scheduler",b)
    f.admit("T7","desk7","scheduler","R2")
    f.invoke("T7","desk7","R1","lookup")
    f.invoke("T7","desk7","R2","directory")
    f.grants.remove(("T7","desk7","scheduler","lookup"))
    f.invoke("T7","desk7","R1","lookup")
    f.invoke("T8","desk8","R1","lookup")
    f.disabled.add(("T7","scheduler"))
    f.invoke("T7","desk7","R2","lookup")
    for event in f.events:
        print(*event)


if __name__=="__main__":
    demo()
