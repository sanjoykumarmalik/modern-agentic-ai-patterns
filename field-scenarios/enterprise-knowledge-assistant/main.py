def decide(tenant, current, evidence, claims):
    allowed = {ref for owner, ref, rev, permitted in evidence
               if owner == tenant and permitted and rev == current}
    if not claims or any(ref not in allowed or not supported
                         for ref, supported in claims):
        return "abstain"
    return sorted({ref for ref, supported in claims})

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
