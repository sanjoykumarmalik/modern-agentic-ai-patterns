"""One simulated transaction under a trusted, static policy snapshot."""
import json
from pathlib import Path

# excerpt
def apply(row, cfg):
    actor, tenant, action, case, target, version, now, enabled = row
    if type(version) is not int or type(now) is not int or min(version,now)<0:
        raise ValueError("invalid version or clock")
    before = cfg["current"]
    def stop(reason):
        return dict(decision=reason, written=False, desk=before)
    if enabled is not True:
        return stop("unavailable")
    if actor != cfg["actor"] or tenant != cfg["tenant"]:
        return stop("scope")
    if action != "assign" or case != cfg["case"] or target not in cfg["allowed"]:
        return stop("policy")
    if version != cfg["version"]:
        return stop("conflict")
    if now >= cfg["expires"]:
        return stop("expired")
    if [actor,tenant,action,case,target,version] != cfg["approved"]:
        return stop("mismatch")
    return dict(decision="permit", written=True, desk=target)
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([apply(x,read("config")) for x in read("cases")],indent=2))
