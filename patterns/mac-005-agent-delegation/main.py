import json
from pathlib import Path


def project(cfg):
    return {k:cfg[k] for k in ("task","record","expiry")}


# excerpt
def receive(reply, cfg):
    hold = {"owner":cfg["owner"], "state":"review"}
    if not isinstance(reply,list) or len(reply) != 6:
        return hold
    task, actor, version, tick, record, finding = reply
    if type(version) is not int or type(tick) is not int:
        return hold
    if version != cfg["version"] or not 0 <= tick < cfg["expiry"]:
        return hold
    if (task,actor,record) != (cfg["task"],cfg["worker"],cfg["record"]):
        return hold
    if finding != cfg["finding"]:
        return hold
    return {"owner":cfg["owner"],"state":"received","finding":finding}
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([receive(case,cfg) for case in cases],indent=2))
