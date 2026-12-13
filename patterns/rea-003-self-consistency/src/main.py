import json, re
from collections import Counter

def units(value, pack):
    if type(value) is not str:
        return None
    match = re.fullmatch(r"([1-9][0-9]{0,4}) (EA|CS)", value)
    if not match:
        return None
    count = int(match[1]) * (pack if match[2] == "CS" else 1)
    return count if count <= 50000 else None

# excerpt
def vote(samples, pack, cfg):
    n = cfg["slots"]
    if type(n) is not int or not 1 <= n <= 9 or len(samples) != n:
        raise ValueError("slot count")
    if type(pack) is not int or not 1 <= pack <= 500:
        raise ValueError("pack")
    gap = cfg["gap"]
    if type(gap) is not int or not 1 <= gap <= n:
        raise ValueError("gap")
    counts = Counter(units(s, pack) for s in samples)
    invalid = counts.pop(None, 0)
    ranked = counts.most_common()
    best, hits = ranked[0] if ranked else (None, 0)
    margin = hits - (ranked[1][1] if len(ranked) > 1 else 0)
    ok = hits * 2 > n and margin >= gap
    return {"proposal": best if ok else None, "margin": margin,
            "invalid": invalid, "support": hits}
# end

def run(case, cfg):
    samples, pack = case["samples"], case["pack"]
    if type(samples) is not list:
        raise ValueError("array required")
    result = vote(samples, pack, cfg)
    base = units(case["line"], pack)
    result.update(rule=base, first=units(samples[0],pack),
                  correct=result["proposal"] == case["gold"]
                  if result["proposal"] is not None else None)
    return result

if __name__ == "__main__":
    import sys
    from pathlib import Path
    path = Path(sys.argv[1] if len(sys.argv)>1 else "examples/input.json")
    data = json.loads(path.read_text())
    settings = json.loads(Path("config.json").read_text())
    print(json.dumps([run(case, settings) for case in data], indent=2, sort_keys=True))
