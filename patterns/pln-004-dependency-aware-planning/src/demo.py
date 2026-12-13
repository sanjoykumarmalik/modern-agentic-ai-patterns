import json
import re
from pathlib import Path
from graphlib import TopologicalSorter, CycleError

def name(s):
    return type(s) is str and re.fullmatch("[a-z][a-z0-9_]{0,31}", s) is not None

def names(v):
    return (type(v) is list and len(v) <= 32 and all(map(name, v))
            and len(v) == len(set(v)))

def run(x, cfg):
    def reject(reason):
        return dict(status=reason, parents={}, waves=[])

    limit = cfg["limit"]
    if type(limit) is not int or limit < 1:
        raise ValueError("bad task limit")
    if (type(x) is not dict or set(x) != {"inputs","tasks"}
            or not names(x["inputs"]) or type(x["tasks"]) is not list
            or not 1 <= len(x["tasks"]) <= limit):
        return reject("invalid")
    sources = set(x["inputs"])
    producer, needs = {}, {}
    for t in x["tasks"]:
        if (type(t) is not dict or set(t) != {"id","needs","gives"}
                or not name(t["id"]) or not names(t["needs"])
                or not name(t["gives"]) or t["id"] in needs):
            return reject("invalid")
        out = t["gives"]
        if out in sources or out in producer:
            return reject("ambiguous")
        producer[out] = t["id"]
        needs[t["id"]] = t["needs"]

    parents = {}
    for task in sorted(needs):
        required = set(needs[task]) - sources
        if not required.issubset(producer):
            return reject("missing")
        parents[task] = sorted(producer[k] for k in required)
    graph = TopologicalSorter(parents)
    try:
        graph.prepare()
    except CycleError:
        return reject("cycle")
    waves = []
    while graph.is_active():
        batch = sorted(graph.get_ready())
        waves.append(batch)
        graph.done(*batch)  # virtual completion for planning only
    return dict(status="planned", parents=parents, waves=waves)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
