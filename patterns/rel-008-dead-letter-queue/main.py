"""Simulated application quarantine with one controlled redrive."""
import json
from pathlib import Path

# excerpt
def replay(events, cfg):
    state = "source"
    attempts = generation = effects = 0
    log = []
    for event in events:
        if state == "closed":
            log.append("ignore")
            continue
        if state == "source":
            if event not in ("fault","malformed","lost_ack","success"):
                raise ValueError("invalid delivery")
            attempts += 1
            if event in ("success","lost_ack"):
                effects = 1
            if event == "success":
                state, result = "closed", "ack"
            elif event == "lost_ack":
                state, result = "held", "uncertain"
            elif event == "malformed" or attempts >= cfg["limit"]:
                state, result = "held", "quarantine"
            else:
                result = "retry"
        elif event == "receipt" and effects:
            state, result = "closed", "reconciled"
        elif event == "approved_absent" and not effects and generation < cfg["redrives"]:
            state, result = "source", "redrive"
            attempts = 0
            generation += 1
        elif event in ("receipt","approved_absent","unverified"):
            result = "block"
        else:
            raise ValueError("invalid review")
        log.append(result)
    return dict(state=state, log=log, generation=generation, effects=effects)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([replay(x,load("config")) for x in load("cases")],indent=2))
