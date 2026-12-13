import json
from pathlib import Path

METHODS = {
    "contact.v1": ("identify","confirm_destination"),
    "contact.v2": ("identify","check_purpose","confirm_destination","review"),
}

def run(x, cfg):
    def stop(status):
        return dict(status=status, next=None)

    if (cfg["active"] not in METHODS or type(cfg["epoch"]) is not int
            or cfg["epoch"]<=0 or type(cfg["tenant"]) is not str or not cfg["tenant"]):
        raise ValueError("bad release")
    fields = {"tenant","method","epoch","verified","receipts"}
    if (type(x) is not dict or set(x)!=fields or type(x["epoch"]) is not int
            or type(x["verified"]) is not bool or type(x["receipts"]) is not list
            or any(type(s) is not str for s in x["receipts"])):
        return stop("invalid")
    if x["tenant"]!=cfg["tenant"]:
        return stop("denied")
    if x["method"]!=cfg["active"] or x["epoch"]!=cfg["epoch"]:
        return stop("stale")
    if not x["verified"]:
        return stop("unverified")
    steps = METHODS[cfg["active"]]
    receipts = tuple(x["receipts"])
    if receipts != steps[:len(receipts)]:
        return stop("conflict")
    if len(receipts)==len(steps):
        return stop("complete")
    return dict(status="guide", next={"procedure":cfg["active"],
                                    "step":steps[len(receipts)]})

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
