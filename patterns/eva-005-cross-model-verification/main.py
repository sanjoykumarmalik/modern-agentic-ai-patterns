"""Compare independent source and target readings of a transfer notice."""
import json
from pathlib import Path

# excerpt
def compare(row, cfg):
    producer, verifier, source, target, intact = row
    if type(intact) is not bool:
        raise ValueError("bad provenance")
    if not intact:
        return "source_review"
    if producer != cfg["producer"] or verifier != cfg["verifier"] or producer == verifier:
        return "model_review"
    for record in (source, target):
        if record is None:
            return "unresolved"
        if type(record) is not list or len(record) != 3:
            raise ValueError("bad reading")
        action, hours, basis = record
        if (action not in ("required","unnecessary") or type(hours) is not int
                or not 1 <= hours <= 48 or basis not in ("elapsed","business")):
            raise ValueError("bad claim")
    for name, a, b in zip(("obligation","duration","basis"),source,target):
        if a != b:
            return name
    return "agree"

def audit(rows, cfg):
    routes = []
    missed = 0
    for inputs, faithful in rows:
        if type(faithful) is not bool:
            raise ValueError("bad audit")
        route = compare(inputs,cfg)
        routes.append(route)
        missed += int(route == "agree" and not faithful)
    return dict(routes=routes, agreed=routes.count("agree"), missed=missed)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps(audit(load("cases"),load("config")),indent=2))
