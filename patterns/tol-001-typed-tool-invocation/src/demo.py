import json
import re
from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class Lookup:
    tenant: str
    order_id: str

def read_order(query, fault):
    if fault == "timeout":
        raise TimeoutError
    data = {("north","O-001"):"packed", ("north","O-002"):"shipped",
            ("south","O-001"):"shipped"}
    key = (query.tenant, query.order_id)
    if key not in data:
        return None
    return ("south" if fault=="tenant" else query.tenant,
            "O-999" if fault=="order" else query.order_id,
            "unknown" if fault=="state" else data[key])

def run(x, cfg):
    calls = 0

    def stop(status, state=None):
        return dict(status=status, calls=calls, state=state)

    if (type(x) is not dict or set(x)!={"proposal","fault"}
            or x["fault"] not in (None,"timeout","tenant","order","state")):
        return stop("invalid")
    p = x["proposal"]
    if p is None:
        return stop("clarify")
    if (type(p) is not dict or set(p)!={"name","arguments"}
            or p["name"]!="orders.status.v1"):
        return stop("invalid")
    args = p["arguments"]
    if (type(args) is not dict or set(args)!={"order_id"}
            or type(args["order_id"]) is not str
            or not re.fullmatch("O-[0-9]{3}",args["order_id"])):
        return stop("invalid")
    if (cfg["enabled"] is not True or type(cfg["orders"]) is not list
            or args["order_id"] not in cfg["orders"]
            or cfg["tenant"] not in ("north","south")):
        return stop("denied")

    query = Lookup(cfg["tenant"], args["order_id"])
    calls += 1
    try:
        result = read_order(query, x["fault"])
    except TimeoutError:
        return stop("unavailable")
    if result is None:
        return stop("unavailable")
    if result[:2] != (query.tenant, query.order_id) or result[2] not in ("packed","shipped"):
        return stop("mismatch")
    return stop("ok", result[2])

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
