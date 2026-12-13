import json
from pathlib import Path

ROLES = {"diagnosis":"technical", "coverage":"contracts", "checklist":"quality"}


def plan(needs, cfg):
    if not isinstance(needs, list) or not 1 <= len(needs) <= 12:
        return {}
    if any(type(k) is not str or k not in ROLES for k in needs):
        return {}
    if not 1 <= len(set(needs)) <= cfg["limit"]:
        return {}
    return {k:(cfg["case"],ROLES[k],cfg["sources"][k]) for k in needs}


def worker(key, assignment, down):
    case, role, source = assignment
    if key in down:
        return (key,case,role,None)
    return (key,case,role,source)


# excerpt
def collect(jobs, replies):
    accepted = {}
    for key, case, role, ref in replies:
        if key in accepted or jobs.get(key) != (case, role, ref):
            return {"state":"hold"}
        accepted[key] = ref
    if not jobs or accepted.keys() != jobs.keys():
        return {"state":"hold"}
    return {"state":"draft", "evidence":{k:accepted[k] for k in jobs}}
# excerpt


def run(needs, down, cfg):
    jobs = plan(needs,cfg)
    if not jobs:
        return {"state":"clarify"}
    replies = [worker(k,v,down) for k,v in jobs.items()]
    return collect(jobs,reversed(replies))


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([run(*case,cfg) for case in cases],indent=2))
