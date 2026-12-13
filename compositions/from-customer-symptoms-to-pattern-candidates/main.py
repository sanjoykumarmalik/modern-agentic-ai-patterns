def decide(events, complete):
    if not complete:
        return ["repair evidence"]
    calls, states = set(), set()
    ranked = []
    for call, action, revision in events:
        if call in calls:
            if "inspect retries" not in ranked:
                ranked.append("inspect retries")
            continue
        calls.add(call)
        state = (action, revision)
        if state in states and "test loop" not in ranked:
            ranked.append("test loop")
        states.add(state)
    return ranked or ["check dependency latency"]

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
