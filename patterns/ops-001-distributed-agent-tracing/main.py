"""Strict offline trace for one synchronous run on a shared logical clock."""
import json
from pathlib import Path

# excerpt
def summarize(rows,cfg):
    nodes={}
    for trace,key,parent,name,start,end in rows:
        if (type(key) is not str or not key or key in nodes
            or type(trace) is not str or not trace or name not in cfg["names"]
            or (parent is not None and type(parent) is not str)
            or type(start) is not int or type(end) is not int or not 0<=start<=end):
            raise ValueError("invalid span")
        nodes[key]=(trace,parent,name,start,end)
    roots=[k for k,v in nodes.items() if v[1] is None]
    if len(roots)!=1:
        raise ValueError("root count")
    root=roots[0]
    children={k:[] for k in nodes}
    for key,(trace,parent,name,start,end) in nodes.items():
        if trace!=nodes[root][0]:
            raise ValueError("mixed trace")
        if parent is None:
            continue
        if parent not in nodes:
            raise ValueError("missing parent")
        a,b=nodes[parent][3:]
        if not a<=start<=end<=b:
            raise ValueError("clock or interval")
        children[parent].append((start,end,key))
    todo=[root]
    result={}
    while todo:
        key=todo.pop()
        start,end=nodes[key][3:]
        cursor,covered=start,0
        for left,right,child in sorted(children[key]):
            covered+=max(0,right-max(cursor,left))
            cursor=max(cursor,right)
            todo.append(child)
        result[key]={"elapsed":end-start,"uncovered":end-start-covered}
    if len(result)!=len(nodes):
        raise ValueError("cycle")
    return result
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    print(json.dumps(summarize(load("cases"),load("config")),indent=2))
