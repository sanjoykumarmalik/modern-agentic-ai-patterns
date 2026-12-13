"""Offline replay of trusted identity-adapter results, never raw tokens."""
import json
from pathlib import Path

# excerpt
def trace(hops, cfg):
    def reject(reason):
        return dict(status=reason, subject=None, actors=[])
    if type(hops) is not list or len(hops)!=len(cfg["path"]):
        return reject("path")
    actors = []
    for hop, expected in zip(hops,cfg["path"]):
        verified, issuer, subject, actor, peer, audience, tenant, minute = hop
        if verified is not True or issuer != cfg["issuer"]:
            return reject("unverified")
        if [actor,audience] != expected or peer != actor:
            return reject("binding")
        if subject != cfg["subject"] or tenant != cfg["tenant"]:
            return reject("continuity")
        if type(minute) is not int or not 0 <= minute < cfg["expires"]:
            return reject("expired")
        actors.append(actor)
    return dict(status="attributed",subject=cfg["subject"],actors=actors)
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([trace(x,read("config")) for x in read("cases")],indent=2))
