def decide(tenant, contract, registry, local, cohort, incidents):
    if incidents:
        return "halt expansion"
    choices = registry.get(tenant,{})
    release = "candidate" if cohort else "stable"
    pin = choices.get(release)
    if not pin or contract != pin[0] or pin[1] not in local:
        return "deny route"
    return [tenant,pin[1]]

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
