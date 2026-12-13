def decide(accounts, fields, consent, generation, ack):
    if not consent:
        return "no outreach"
    if len(set(accounts)) != 1:
        return "resolve account"
    if any(not fields.get(k) for k in ("need","channel","window")):
        return "clarify"
    return "sales owns" if ack == generation else "desk owns"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
