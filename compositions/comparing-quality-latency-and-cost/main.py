from fractions import Fraction
from math import ceil

def decide(rows, floor, deadline):
    options = []
    for name, spend, results, times in rows:
        if not times or len(results) != len(times):
            return "incomplete"
        p95 = sorted(times)[ceil(0.95 * len(times)) - 1]
        hits = sum(results)
        if hits and hits * 100 >= floor * len(times) and p95 <= deadline:
            options.append((Fraction(spend, hits), p95, name))
    return min(options)[2] if options else "hold"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
