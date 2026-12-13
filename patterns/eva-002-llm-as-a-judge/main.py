"""Replay blinded pairwise judge outputs and compare to held-out labels."""
import json
from pathlib import Path

# excerpt
def decide(votes):
    if type(votes) is not list or len(votes) != 2:
        raise ValueError("need both orders")
    first, reverse = votes
    if any(v not in ("A","B","tie","unknown") for v in votes):
        raise ValueError("bad label")
    if first == "unknown" or reverse == "unknown":
        return "review"
    mapped = {"A":"B","B":"A","tie":"tie"}[reverse]
    return first if first == mapped else "review"

def evaluate(rows, cfg):
    seen = set()
    results = []
    hits = errors = 0
    for key, votes, label in rows:
        if type(key) is not str or not key.strip() or key in seen:
            raise ValueError("invalid pair id")
        if label not in ("A","B","tie"):
            raise ValueError("invalid reference")
        seen.add(key)
        result = decide(votes)
        results.append(result)
        if result != "review":
            if result == label:
                hits += 1
            else:
                errors += 1
    n = len(results)
    scored = hits + errors
    enough = n >= cfg["minimum"] and scored > 0
    ok = (enough and scored*100 >= n*cfg["coverage_pct"]
          and hits*100 >= scored*cfg["agreement_pct"])
    return dict(results=results, total=n, scored=scored, correct=hits,
                errors=errors, review=n-scored, gate="pass" if ok else "hold")
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps(evaluate(load("cases"),load("config")),indent=2))
