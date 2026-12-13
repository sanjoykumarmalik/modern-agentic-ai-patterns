def decide(order, policy, age_days, limit, disputed):
    if not order or not policy or age_days < 0:
        return "verify record"
    if disputed:
        return "staff review"
    return "offer return" if age_days <= limit else "explain exception route"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
