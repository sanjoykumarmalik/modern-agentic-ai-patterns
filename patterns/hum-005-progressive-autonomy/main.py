"""Offline simulation for HUM-005. Apply a controlled one-stage promotion policy."""
import json
from pathlib import Path


# excerpt
def assess(row, cfg):
    stage, sample, errors, critical, approved, rollback = row
    if stage not in cfg["stages"] or any(type(x) is not int or x<0 for x in (sample,errors,critical)):
        raise ValueError("invalid evidence")
    if critical > errors or errors > sample or type(approved) is not bool or type(rollback) is not bool:
        raise ValueError("invalid evidence")
    if critical or not rollback:
        return "draft"
    if sample < cfg["minimum"] or errors*10000 > sample*cfg["max_bps"]:
        return "supervised" if stage == "limited" else stage
    if not approved:
        return stage
    levels=cfg["stages"]
    return levels[min(levels.index(stage)+1,len(levels)-1)]
# excerpt


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([assess(case,cfg) for case in cases],indent=2))
