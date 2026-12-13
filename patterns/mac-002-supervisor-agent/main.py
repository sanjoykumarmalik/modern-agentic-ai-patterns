import json
from pathlib import Path


# excerpt
def supervise(events, cfg):
    required = set(cfg["required"])
    seen, actions = set(), []
    stalls = 0
    redirected = False
    for source, fact in events[:cfg["budget"]]:
        if source not in cfg["allowed"] or (fact and fact not in required):
            return actions + ["stop"]
        if fact and fact not in seen:
            seen.add(fact)
            stalls = 0
        else:
            stalls += 1
        if seen == required:
            return actions + ["ready"]
        if len(actions) + 1 == cfg["budget"]:
            return actions + ["review"]
        if stalls >= cfg["stalls"]:
            if redirected:
                return actions + ["review"]
            redirected = True
            stalls = 0
            actions.append("redirect:" + sorted(required - seen)[0])
        else:
            actions.append("continue")
    return actions + ["review"]
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([supervise(case,cfg) for case in cases],indent=2))
