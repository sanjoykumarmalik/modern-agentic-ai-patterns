import json
from pathlib import Path

DEPS = {"validate_address": {"address"},
        "quote_A": {"stock"},
        "route_A": {"validate_address", "quote_A"},
        "draft_A": {"route_A"}}

def natural(v):
    return type(v) is int and v >= 0

def run(x, cfg):
    def stop(status):
        return dict(status=status, keep=[], remove=[], add=[])

    if (not all(natural(cfg[k]) for k in ("max_repairs","quantity","latest_day"))
            or not cfg["quantity"]):
        raise ValueError("bad policy")
    fields = {"version","event","repairs","effect","changes","offer"}
    if (type(x) is not dict or set(x) != fields
            or not all(natural(x[k]) for k in ("version","event","repairs"))
            or x["effect"] not in ("none","held","unknown")):
        return stop("invalid")
    if x["event"] <= x["version"]:
        return stop("ignore")
    if x["event"] != x["version"] + 1:
        return stop("refresh")
    if x["effect"] != "none":
        return stop("reconcile")
    if x["repairs"] >= cfg["max_repairs"]:
        return stop("limit")
    changes, offer = x["changes"], x["offer"]
    if (type(changes) is not list or not 1 <= len(changes) <= 2
            or any(k not in ("stock","address") for k in changes)
            or len(set(changes)) != len(changes) or "stock" not in changes):
        return stop("invalid")
    if offer is None:
        return stop("unfilled")
    if (type(offer) is not dict or set(offer) != {"units","day"}
            or not all(natural(v) for v in offer.values())):
        return stop("invalid")
    if offer["units"] < cfg["quantity"] or offer["day"] > cfg["latest_day"]:
        return stop("unfilled")

    dirty = set(changes)
    for step, inputs in DEPS.items():  # producer before consumer
        if inputs & dirty:
            dirty.add(step)
    keep = [s for s in DEPS if s not in dirty]
    remove = [s for s in DEPS if s in dirty]
    add = ([] if keep else ["validate_address"]) + ["quote_B","route_B","draft_B"]
    return dict(status="review", keep=keep, remove=remove, add=add)

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
