def decide(region, day, rules, evidence, reviewer):
    active = [ref for area, start, end, ref in rules
              if area == region and start <= day < end]
    if len(active) != 1:
        return "resolve applicability"
    if active[0] not in evidence:
        return "request evidence"
    return "reviewed pack" if reviewer == active[0] else "expert review"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
