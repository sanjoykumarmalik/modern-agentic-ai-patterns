"""Optional solution. Run python -m evaluations.solution from the chapter directory."""
from src.lab import cases, run, TOOLS


def hint_first(policy, trace):
    if not trace:
        return "index"
    tried = {event["tool"] for event in trace}
    hint = trace[0]["hint"]
    order = list(TOOLS[1:])
    if hint in order:
        order.remove(hint)
        order.insert(0, hint)
    return next((source for source in order if source not in tried), None)


def experiment(limit):
    data = cases()
    results = [run(c, "routed", limit, selector=hint_first) for c in data]
    verified = sum(row["receipt"] is not None and row["receipt"] == case["expected"]
                   for row, case in zip(results, data))
    false = sum(row["status"] == "CONFIRMED" for row in results) - verified
    return verified, false, sum(row["reads"] for row in results)


if __name__ == "__main__":
    for limit in (2, 3):
        verified, false, reads = experiment(limit)
        print(f"hint-first limit={limit} verified={verified} false={false} reads={reads}")
