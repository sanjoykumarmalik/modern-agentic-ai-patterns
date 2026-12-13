import json
from pathlib import Path

TITLES = {"R":"Returns","D":"Delivery","X":"Return exclusions"}
BODY = {"R":"Return within 30 days. Check X.",
        "X":"Personalized items are excluded.",
        "D":"Standard delivery takes five working days."}
REQUIRED = {"return":["R","X"], "delivery":["D"]}

def run(x, cfg):
    opened, outline = [], []

    def finish(reason):
        return dict(status=reason, outline=outline, read=opened,
                    evidence=[BODY[k] for k in opened] if reason=="ready" else [])

    if type(cfg["reads"]) is not int or cfg["reads"] < 1 or cfg["revision"]!="r5":
        raise ValueError("bad manual configuration")
    if (type(x) is not dict or set(x)!={"revision","permitted","choices","topic"}
            or x["topic"] not in ("return","delivery")
            or type(x["permitted"]) is not list or type(x["choices"]) is not list
            or len(x["choices"]) > 4):
        return finish("invalid")
    if x["revision"] != cfg["revision"]:
        return finish("stale")
    allowed = x["permitted"]
    if any(type(k) is not str or k not in TITLES for k in allowed):
        return finish("invalid")
    if len(allowed)!=len(set(allowed)):
        return finish("invalid")
    visible = [k for k in ("R","D") if k in allowed]
    outline.extend(visible)
    required = REQUIRED[x["topic"]]
    for key in x["choices"]:
        if len(opened) >= cfg["reads"]:
            return finish("budget")
        if key is None:
            return finish("incomplete")
        if key not in visible or key not in allowed:
            return finish("unavailable")
        if key in opened:
            return finish("repeated")
        if key != required[len(opened)]:
            return finish("incomplete")
        opened.append(key)
        if key=="R" and "X" in allowed:
            visible.append("X")
        if opened==required:
            return finish("ready")
    return finish("incomplete")

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
