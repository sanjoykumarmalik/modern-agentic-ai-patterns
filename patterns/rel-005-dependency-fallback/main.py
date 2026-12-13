"""Fixed secondary reader, synthetic responses, no real endpoints."""
import json
from pathlib import Path

# excerpt
def resolve(row, cfg):
    primary, permission, schema, capacity, remaining, reply = row
    def result(route, calls=0, value=None):
        return dict(route=route, secondary_calls=calls, value=value)
    if primary == "ok":
        return result("primary")
    if primary not in ("outage","timeout","open"):
        return result("stop")
    if permission is not True:
        return result("policy")
    if schema != cfg["schema"]:
        return result("incompatible")
    if capacity is not True:
        return result("capacity")
    if type(remaining) is not int or remaining < cfg["slot"]+cfg["reserve"]:
        return result("deadline")
    if reply is None:
        return result("unavailable",1)
    tenant, case, revision, age, value = reply
    if tenant != cfg["tenant"] or case != cfg["case"]:
        return result("isolate",1)
    if type(revision) is not int or revision < cfg["minimum_revision"]:
        return result("stale",1)
    if type(age) is not int or not 0 <= age < cfg["ttl"]:
        return result("stale",1)
    if value not in cfg["states"]:
        return result("invalid",1)
    return result("secondary",1,value)
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([resolve(x,read("config")) for x in read("cases")],indent=2))
