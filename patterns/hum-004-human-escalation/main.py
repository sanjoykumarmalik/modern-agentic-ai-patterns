import json
from pathlib import Path


# excerpt
def escalate(reason, refs, ack, tick, cfg):
    if type(tick) is not int or tick<0 or type(reason) is not str or type(refs) is not list:
        raise ValueError("envelope")
    queue=cfg["routes"].get(reason)
    packet=[k for k in cfg["allowed"] if k in refs]
    held={"owner":cfg["owner"],"state":"manual","notify":cfg["backup"]}
    if not queue or not packet or tick>=cfg["deadline"]:
        return held
    if ack and ack!=queue:
        return held
    return {"owner":queue if ack else cfg["owner"],
            "state":"accepted" if ack else "pending",
            "queue":queue,"refs":packet}
# excerpt


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([escalate(*case,cfg) for case in cases],indent=2))
