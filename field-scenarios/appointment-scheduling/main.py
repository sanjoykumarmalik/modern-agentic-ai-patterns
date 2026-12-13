def decide(intent, slot, approval, state, ledger):
    matches = [s for key,s in ledger if key == intent]
    if matches:
        return "confirmed" if matches == [slot] else "investigate"
    if state in ("sent","unknown"):
        return "pending reconciliation"
    if approval != [intent,slot]:
        return "request confirmation"
    if state == "new":
        return "reserve once"
    return "hold"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
