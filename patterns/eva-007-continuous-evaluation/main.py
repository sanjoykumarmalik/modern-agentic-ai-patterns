"""One closed intake cohort. Replay synthetic human rubric outcomes."""
import json,hashlib
from pathlib import Path

# excerpt
def selected(key, cfg):
    raw = (cfg["seed"] + ":" + key).encode()
    return int(hashlib.sha256(raw).hexdigest(),16) % 100 < cfg["percent"]

def assess(rows, cfg):
    seen = set()
    total = labeled = failed = 0
    for key, rubric, outcome in rows:
        if type(key) is not str or not key or key in seen:
            raise ValueError("invalid event")
        seen.add(key)
        if rubric != cfg["rubric"]:
            raise ValueError("mixed rubric")
        if outcome not in ("pass","fail",None):
            raise ValueError("bad outcome")
        if not selected(key, cfg):
            continue
        total += 1
        if outcome is not None:
            labeled += 1
            failed += int(outcome == "fail")
    missing = total - labeled
    if not total or total < cfg["minimum"]:
        decision = "insufficient"
    elif failed*100 > total*cfg["max_pct"]:
        decision = "alert"
    elif (failed+missing)*100 > total*cfg["max_pct"]:
        decision = "pending"
    else:
        decision = "within"
    return dict(sample=total, labeled=labeled, failed=failed,
                missing=missing, decision=decision)
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([assess(w,read("config")) for w in read("cases")],indent=2))
