"""Select a limited response from trusted capability flags."""
import json
from pathlib import Path

# excerpt
def respond(row, cfg):
    authorized, live, generation, guide, age, scope = row
    if any(type(x) is not bool for x in (authorized,generation,guide,scope)):
        raise ValueError("invalid flag")
    if type(age) is not int or age < 0:
        raise ValueError("invalid age")
    def output(mode, status=None, link=None):
        return dict(mode=mode, status=status, link=link,
                    message=cfg["messages"][mode], can_submit=False)
    if not authorized:
        return output("restricted")
    if live is not None:
        if live not in cfg["states"]:
            raise ValueError("invalid live status")
        return output("full" if generation else "record", live)
    if guide and scope and age < cfg["ttl"]:
        return output("guide", link=cfg["path"])
    return output("unavailable")
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([respond(row,read("config")) for row in read("cases")],indent=2))
