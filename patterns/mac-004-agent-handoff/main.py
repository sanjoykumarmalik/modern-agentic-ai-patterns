import json
from pathlib import Path


def packet(cfg, record):
    return {"case":cfg["case"],"version":cfg["version"],
            "refs":[k for k in cfg["allowed"] if k in record]}


# excerpt
def transfer(events, cfg):
    owner, version = cfg["owner"], cfg["version"]
    state = "pending"
    for action, actor, expected, tick in events[:8]:
        if tick >= cfg["expires"]:
            state = "expired"
            break
        if actor != cfg["recipient"] or expected != version:
            continue
        if action == "decline":
            state = "declined"
            break
        if action == "accept":
            owner, version, state = actor, version + 1, "accepted"
            break
    return {"owner":owner, "version":version, "state":state}
# excerpt


if __name__ == "__main__":
    C = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([transfer(case,C) for case in cases],indent=2))
