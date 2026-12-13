import json
import hashlib

def canonical(doc, limit):
    if type(doc) is not dict or set(doc) != {"revision","currency","lines","total"}:
        raise ValueError("fields")
    if any(type(doc[k]) is not str or not doc[k].strip() or len(doc[k])>64
           for k in ("revision","currency")):
        raise ValueError("identity")
    if type(doc["total"]) is not int or doc["total"] < 0:
        raise ValueError("total")
    lines = doc["lines"]
    if type(lines) is not list or not 1 <= len(lines) <= limit:
        raise ValueError("rows")
    items = {}
    for row in lines:
        if type(row) is not list or len(row)!=3:
            raise ValueError("line")
        key, qty, price = row
        if type(key) is not str or not key.strip() or len(key)>64 or key in items:
            raise ValueError("line_id")
        if any(type(x) is not int or not 1 <= x <= 1000000 for x in (qty,price)):
            raise ValueError("quantity_or_price")
        items[key] = (qty,price)
    return items, sum(q*p for q,p in items.values())

# excerpt
def verify(candidate, record, cfg):
    cap = cfg["max_lines"]
    if type(cap) is not int or not 1 <= cap <= 500:
        raise ValueError("max_lines")
    try:
        expected, due = canonical(record,cap)
    except ValueError:
        return "unknown", "source", None
    if due != record["total"] or record["currency"] != cfg["currency"]:
        return "unknown", "source", None
    try:
        found, amount = canonical(candidate,cap)
    except ValueError as err:
        return "reject", str(err), None
    if record["revision"] != candidate["revision"]:
        return "unknown", "revision", None
    if candidate["currency"] != record["currency"]:
        return "reject", "currency", None
    if amount != candidate["total"]:
        return "reject", "arithmetic", None
    if found != expected:
        return "reject", "line_mismatch", None
    proof = json.dumps([record["revision"],record["currency"],found,amount],
                       sort_keys=True,separators=(",",":")).encode()
    return "verified", "match", hashlib.sha256(proof).hexdigest()
# end

def run(case,cfg):
    c, r = case["candidate"],case["record"]
    status,reason,digest=verify(c,r,cfg)
    weak = (type(c) is dict and type(r) is dict
            and type(c.get("total")) is int and c["total"] == r.get("total"))
    return dict(status=status,reason=reason,digest=digest,total_only=weak)

if __name__ == "__main__":
    import sys
    from pathlib import Path
    path = Path(sys.argv[1] if len(sys.argv)>1 else "examples/input.json")
    data = json.loads(path.read_text())
    settings = json.loads(Path("config.json").read_text())
    print(json.dumps([run(case, settings) for case in data], indent=2, sort_keys=True))
