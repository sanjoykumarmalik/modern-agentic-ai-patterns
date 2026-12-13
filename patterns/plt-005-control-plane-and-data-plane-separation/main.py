def decide(active, proposed, now, minimum, revoked):
    if revoked:
        return "stop"
    revision, until = active
    if proposed:
        seq, expiry, verified, complete = proposed
        if verified and complete and seq > revision and expiry > now:
            revision, until = seq, expiry
    if revision < minimum or until <= now:
        return "hold"
    return revision

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
