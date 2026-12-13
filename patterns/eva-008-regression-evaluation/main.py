"""Paired regression gate with non-negotiable protected cases."""
import json
from pathlib import Path

# excerpt
def gate(rows, cfg):
    expected = set(cfg["ids"])
    protected = set(cfg["protected"])
    if not expected or not protected <= expected:
        raise ValueError("invalid manifest")
    seen = set()
    fixed, lost, blocked = [], [], []
    for key, old, new in rows:
        if key not in expected or key in seen:
            raise ValueError("unexpected or duplicate case")
        if type(old) is not bool or type(new) is not bool:
            raise ValueError("missing verdict")
        seen.add(key)
        if old and not new:
            lost.append(key)
        if not old and new:
            fixed.append(key)
        if key in protected and not new:
            blocked.append(key)
    if seen != expected:
        raise ValueError("incomplete run")
    delta = len(fixed)-len(lost)
    release = not blocked and not lost and delta >= cfg["minimum_gain"]
    return dict(fixed=sorted(fixed), lost=sorted(lost), blocked=sorted(blocked),
                delta=delta, decision="eligible" if release else "hold")
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([gate(x,read("config")) for x in read("cases")],indent=2))
