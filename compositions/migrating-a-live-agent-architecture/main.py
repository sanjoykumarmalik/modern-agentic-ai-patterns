def decide(pin, new, equivalent, allowed, outstanding, fenced):
    if pin:
        if pin in allowed:
            return "resume " + pin
        return "convert" if equivalent and new in allowed else "hold"
    if new not in allowed or not equivalent:
        return "keep old route"
    if outstanding or not fenced:
        return "new traffic only"
    return "retire old reader"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
