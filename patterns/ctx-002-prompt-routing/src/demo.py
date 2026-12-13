import json
from pathlib import Path

REGISTRY = {
    "late": ("late.v2", ("delivery_date","tracking_ref")),
    "damage": ("damage.v2", ("item_ref","damage_description")),
}

def run(x, cfg):
    enabled = cfg["enabled"]
    if (cfg["version"] != "v2" or type(enabled) is not list
            or any(type(k) is not str or k not in REGISTRY for k in enabled)
            or len(set(enabled)) != len(enabled)):
        raise ValueError("bad prompt release")
    template = None

    def stop(status, ask=None):
        return dict(status=status, template=template, ask=ask)

    if (type(x) is not dict or set(x) != {"message","label","answer"}
            or type(x["message"]) is not str
            or not 1 <= len(x["message"]) <= 500 or not x["message"].strip()):
        return stop("invalid")
    label = x["label"]
    if label in ("mixed", "unknown"):
        return stop("review")
    if type(label) is not str or label not in REGISTRY:
        return stop("unavailable")
    if label not in enabled:
        return stop("disabled")
    template, allowed = REGISTRY[label]
    answer = x["answer"]
    if answer is None:
        return stop("unavailable")
    if (type(answer) is not dict or set(answer) != {"ask"}
            or answer["ask"] not in allowed):
        return stop("mismatch")
    return stop("draft", answer["ask"])

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
