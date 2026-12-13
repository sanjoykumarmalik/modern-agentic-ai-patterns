import json
from pathlib import Path

EDGES = {
    "collecting":{"ballot":"collecting","close":"sealed","cancel":"cancelled"},
    "sealed":{"approve":"approved","reject":"cancelled","cancel":"cancelled"},
    "approved":{"release":"released","cancel":"cancelled"},
}


# excerpt
def replay(events, cfg):
    state = cfg["initial"]
    rejected, intents = [], 0
    for i, event in enumerate(events[:cfg["limit"]]):
        if state in cfg["terminal"] or type(event) is not str:
            rejected.append(i)
            continue
        target = EDGES[state].get(event)
        if target is None:
            rejected.append(i)
            continue
        state = target
        if state == "released":
            intents += 1
    return {"state":state,"intents":intents,"rejected":rejected,
            "remaining":max(0,len(events)-cfg["limit"])}
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([replay(events,cfg) for events in cases],indent=2))
