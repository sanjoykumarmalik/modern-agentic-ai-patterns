import json
from pathlib import Path


def critique(peer, cfg):
    claim, ref = peer
    if cfg["facts"].get(ref) != claim:
        return "unsupported"
    if claim not in cfg["decisive"]:
        return "insufficient"
    return "stands"


# excerpt
def debate(pair, cfg):
    if not isinstance(pair,list) or len(pair) != 2 or any(
        type(p) is not list or len(p)!=2 or not all(type(s) is str for s in p)
        for p in pair):
        return {"state":"review"}
    objections = [critique(peer,cfg) for peer in reversed(pair)]
    final = [p if verdict == "stands" else None
             for p,verdict in zip(pair,reversed(objections))]
    claims = {p[0] for p in final if p and cfg["facts"].get(p[1]) == p[0]}
    report = {"state":"review","objections":objections}
    if len(claims) == 1:
        report.update(state="draft",claim=next(iter(claims)))
    return report
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([debate(pair,cfg) for pair in cases],indent=2))
