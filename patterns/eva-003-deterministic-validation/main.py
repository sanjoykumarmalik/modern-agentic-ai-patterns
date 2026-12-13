"""Validate a decoded invoice against an independent source snapshot."""
import json
from pathlib import Path

# excerpt
def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate key")
        obj[key] = value
    return obj

def validate(doc, cfg):
    if type(doc) is not dict or set(doc) != {"currency","lines","total"}:
        return "shape"
    if doc["currency"] != cfg["currency"]:
        return "currency"
    lines = doc["lines"]
    def amount(x):
        return type(x) is int and 0 <= x <= cfg["max_minor"]
    if not amount(doc["total"]):
        return "amount"
    if type(lines) is not list or not 1 <= len(lines) <= cfg["max_lines"]:
        return "lines"
    seen = set()
    subtotal = 0
    for line in lines:
        if type(line) is not list or len(line) != 2:
            return "shape"
        key, value = line
        if type(key) is not str or key not in cfg["line_ids"]:
            return "unknown_line"
        if key in seen:
            return "duplicate"
        if not amount(value):
            return "amount"
        seen.add(key)
        subtotal += value
    if seen != set(cfg["line_ids"]):
        return "incomplete"
    if subtotal != doc["total"]:
        return "sum_mismatch"
    if doc["total"] != cfg["printed_total"]:
        return "source_mismatch"
    return "pass"
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text(), object_pairs_hook=unique)
    print(json.dumps([validate(x,load("config")) for x in load("cases")],indent=2))
