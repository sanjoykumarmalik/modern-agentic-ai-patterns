from pathlib import Path
import json


# excerpt
def consume(events, cfg):
    seen, log, state = {}, [], "waiting"
    for row in events[:cfg["limit"]]:
        if not isinstance(row,list) or len(row)!=4:
            log.append("invalid")
            continue
        key, run, attempt, status = row
        if type(key) is not str or not key or type(attempt) is not int or status not in ("ready","failed"):
            log.append("invalid")
        elif (run,attempt) != (cfg["run"],cfg["attempt"]):
            log.append("foreign")
        elif key in seen:
            log.append("duplicate" if seen[key]==status else "conflict")
        elif state != "waiting":
            log.append("late")
        else:
            seen[key] = status
            state = "queued" if status=="ready" else "review"
            log.append("accepted")
    return {"state":state,"log":log,"intents":int(state=="queued")}
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([consume(case,cfg) for case in cases],indent=2))
