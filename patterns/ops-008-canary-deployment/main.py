def decide(n, bad, control_n, control_bad, breach, closed):
    if breach:
        return "stop"
    if not (0 <= bad <= n and 0 <= control_bad <= control_n):
        return "invalid counts"
    if not closed or min(n, control_n) < 100:
        return "hold"
    delta = bad * control_n - control_bad * n
    if bad * 100 > 5 * n or 100 * delta > 2 * n * control_n:
        return "rollback"
    return "advance one step"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
