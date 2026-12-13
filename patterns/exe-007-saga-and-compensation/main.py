import json
from pathlib import Path


# excerpt
def saga(failure, blocked, cfg):
    steps, undo = cfg["steps"], cfg["undo"]
    if failure not in [""]+steps+["?"+x for x in steps]:
        raise ValueError("failure point")
    committed, actions = [], []
    for step in steps:
        if failure == "?"+step:
            return {"state":"unknown","open":committed,"probe":step}
        if failure == step:
            while committed:
                action = undo[committed[-1]]
                if action == blocked:
                    return {"state":"repair","open":committed,
                            "actions":actions,"retry":action}
                actions.append(action)
                committed.pop()
            return {"state":"compensated","open":[],"actions":actions}
        committed.append(step)
    return {"state":"confirmed","open":committed,"actions":[]}
# excerpt


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([saga(*case,cfg) for case in cases],indent=2))
