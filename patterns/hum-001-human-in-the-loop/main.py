from pathlib import Path
import json


# excerpt
def decide(reply, cfg):
    if reply is None:
        return {"state":"waiting"}
    if type(reply) is not list or len(reply)!=5:
        return {"state":"invalid"}
    case, rev, actor, choice, source = reply
    if type(rev) is not int or not all(type(s) is str for s in [case,actor,choice,source]):
        return {"state":"invalid"}
    if (case,rev)!=(cfg["case"],cfg["revision"]) or actor not in cfg["reviewers"]:
        return {"state":"denied"}
    if choice=="unsure":
        return {"state":"escalate"}
    if choice not in cfg["choices"] or cfg["sources"].get(source)!=choice:
        return {"state":"check_evidence"}
    return {"state":"resolved","serial":choice,"source":source}
# excerpt


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([decide(case,cfg) for case in cases],indent=2))
