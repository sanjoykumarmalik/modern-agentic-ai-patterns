from pathlib import Path
import json


# excerpt
def resume(events, cfg):
    state, log = "waiting", []
    for row in events[:cfg["limit"]]:
        if state != "waiting":
            log.append("closed")
            continue
        if not isinstance(row,list) or len(row)!=5:
            log.append("invalid")
            continue
        wait, rev, actor, decision, tick = row
        if type(tick) is not int or tick<0 or type(rev) is not int:
            log.append("invalid")
        elif tick >= cfg["expires"]:
            state = "expired"
            log.append("timeout")
        elif (wait,rev,actor)!=(cfg["wait"],cfg["revision"],cfg["reviewer"]):
            log.append("denied")
        elif decision not in ("approve","reject"):
            log.append("invalid")
        else:
            state = "resumed" if decision=="approve" else "rejected"
            log.append("consumed")
    return {"state":state,"log":log}
# excerpt


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([resume(seq,cfg) for seq in cases],indent=2))
