def decide(remaining, matching, approval, receipt, probes):
    if receipt == "unknown":
        return "reconcile action"
    if receipt == "committed":
        if len(probes) >= 3 and all(probes[-3:]):
            return "verified"
        return "escalate" if remaining <= 0 else "observe"
    if remaining <= 0 or not matching:
        return "escalate"
    return "request review" if not approval else "propose single dispatch"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
