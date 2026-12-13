import json
import hashlib
from pathlib import Path


def digest(obj):
    body=json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)
    return hashlib.sha256(body.encode()).hexdigest()


# excerpt
def gate(candidate, tick, actor, consent, cfg, used):
    if type(tick) is not int or not 0 <= tick < cfg["expires"]:
        return "hold"
    if consent is not True or actor != cfg["reviewer"]:
        return "hold"
    expected = digest(cfg["proposal"])
    if candidate != cfg["proposal"] or digest(candidate)!=expected:
        return "hold"
    if expected in used:
        return "duplicate"
    used.add(expected)
    return "authorized"
# excerpt


def run(case,cfg):
    patch,tick,actor,consent=case
    candidate={**cfg["proposal"],**patch}
    used=set()
    return [gate(candidate,tick,actor,consent,cfg,used) for _ in range(2)]


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([run(case,cfg) for case in cases],indent=2))
