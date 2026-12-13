import json
from pathlib import Path
from collections import defaultdict
CFG=json.loads(Path("config.json").read_text())

def index(rows,org):
    edges=defaultdict(set)
    data={}
    for row in rows:
        if type(row) is not list or len(row)!=5 or not all(
            type(x) is str and x.isalpha() for x in row):
            raise ValueError("report")
        key,tenant,u,v,theme=row
        if tenant!=org:
            continue
        if data.setdefault(key,row)!=row:
            raise ValueError("collision")
        edges[u].add(v)
        edges[v].add(u)
    groups={}
    seen=set()
    for start in sorted(edges):
        if start in seen:
            continue
        todo=[start]
        members=set()
        while todo:
            node=todo.pop()
            if node in members:continue
            members.add(node)
            todo.extend(edges[node]-members)
        seen.update(members)
        summary=defaultdict(list)
        for key,_,u,v,theme in data.values():
            if u in members:
                summary[theme].append(key)
        groups[start]={k:sorted(v) for k,v in sorted(summary.items())}
    return groups

# core
def reduce_groups(groups, budget):
    if type(budget) is not int or not 0<=budget<=CFG["limit"]:
        raise ValueError("budget")
    names=sorted(groups)
    selected=names[:budget]
    complete=bool(names) and len(selected)==len(names)
    findings=defaultdict(set)
    if complete:
        for name in selected:
            for theme,ids in groups[name].items():
                findings[theme].update(ids)
    return dict(covered=len(selected),total=len(names),
                status="complete" if complete else "insufficient",
                recurring={t:sorted(ids) for t,ids in sorted(findings.items())
                           if len(ids)>=2})
# core

def simulate(case):
    org,budget,exclude=case
    rows=[r for r in CFG["reports"] if r[0] not in exclude]
    return reduce_groups(index(rows,org),budget)

if __name__=="__main__":
    print(json.dumps([simulate(x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
