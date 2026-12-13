from graphlib import TopologicalSorter, CycleError
import json
from pathlib import Path


def validate(deps, width):
    if type(width) is not int or not 1 <= width <= 4 or not 1 <= len(deps) <= 32:
        raise ValueError("limits")
    for parents in deps.values():
        if not set(parents) <= deps.keys() or len(set(parents)) != len(parents):
            raise ValueError("invalid predecessors")
    TopologicalSorter(deps).prepare()


# excerpt
def execute(fail, cfg):
    deps, width = cfg["deps"], cfg["width"]
    validate(deps,width)
    pending, ok, failed, waves = set(deps), set(), set(), []
    while pending:
        ready = sorted(k for k in pending if set(deps[k]) <= ok)[:width]
        if not ready:
            break
        waves.append(ready)
        for k in ready:
            pending.remove(k)
            (failed if k in fail else ok).add(k)
    return {"waves":waves,"failed":sorted(failed),"blocked":sorted(pending)}
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([execute(case,cfg) for case in cases],indent=2))
