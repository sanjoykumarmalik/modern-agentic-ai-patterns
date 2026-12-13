"""Serialized events for one dependency. Times are virtual seconds."""
import json
from pathlib import Path

# excerpt
def replay(events, cfg):
    state, failures, epoch = "closed", 0, 0
    until = 0
    active, seen, log = {}, set(), []
    last = 0
    for now, action, key in events:
        if type(now) is not int or now < last or type(key) is not str or not key:
            raise ValueError("invalid event")
        last = now
        if state == "half" and now >= until:
            state, until, epoch = "open", now+cfg["cooldown"], epoch+1
        if action == "start":
            if key in seen:
                raise ValueError("duplicate request")
            seen.add(key)
            if state == "closed":
                result = "allow"
            elif state == "open" and now >= until:
                state, until, result = "half", now+cfg["lease"], "probe"
            else:
                log.append("reject")
                continue
            active[key] = epoch
        elif action in ("ok","fault","neutral"):
            if active.pop(key,None) != epoch:
                result = "ignore"
            elif state == "half":
                epoch += 1
                if action == "ok":
                    state, failures, result = "closed", 0, "recover"
                else:
                    state, until, result = "open", now+cfg["cooldown"], "reopen"
            else:
                if action == "fault":
                    failures += 1
                elif action == "ok":
                    failures = 0
                result = "record"
                if failures >= cfg["threshold"]:
                    state, until, epoch = "open", now+cfg["cooldown"], epoch+1
                    result = "trip"
        else:
            raise ValueError("unknown action")
        log.append(result)
    return dict(log=log, state=state)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([replay(x,load("config")) for x in load("cases")],indent=2))
