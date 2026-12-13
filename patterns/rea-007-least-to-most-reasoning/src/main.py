import json

STAGES = ("item", "window", "route")

def facts(case):
    if type(case["kind"]) is not str or case["kind"] not in ("standard","custom"):
        raise ValueError("kind")
    if type(case["age"]) is not int or not 0 <= case["age"] <= 3650:
        raise ValueError("age")
    if type(case["sealed"]) is not bool:
        raise ValueError("sealed")
    return {k:case[k] for k in ("kind","age","sealed")}

def rule(f):
    return "desk" if f["sealed"] and f["age"] <= (
        7 if f["kind"] == "custom" else 30) else "specialist"

# excerpt
def solve(f, ask, cap):
    if type(cap) is not int or not 0 <= cap <= 3:
        raise ValueError("cap")
    accepted, calls = {}, []
    for stage in STAGES:
        if len(calls) == cap:
            return "budget", accepted, calls
        if stage == "item":
            context = {"kind":f["kind"]}
            expected = f["kind"]
        elif stage == "window":
            context = {"item":accepted["item"], "age":f["age"]}
            days = {"custom":7, "standard":30}[context["item"]]
            expected = context["age"] <= days
        else:
            context = {"window":accepted["window"], "sealed":f["sealed"]}
            expected = "desk" if all(context.values()) else "specialist"
        calls.append(stage)
        answer = ask(stage, context)
        if answer is None:
            return "unknown", accepted, calls
        if type(answer) is not type(expected) or answer != expected:
            return "mismatch", accepted, calls
        accepted[stage] = answer
    return "proposed", accepted, calls
# end

def run(case, cfg):
    f = facts(case)
    def replay(stage,context):
        return case["answers"].get(stage)
    status,accepted,calls = solve(f,replay,cfg["cap"])
    return dict(status=status,accepted=accepted,calls=calls,baseline=rule(f),
                single=case["single"],proposal=accepted.get("route"))

if __name__ == "__main__":
    import sys
    from pathlib import Path
    path = Path(sys.argv[1] if len(sys.argv)>1 else "examples/input.json")
    data = json.loads(path.read_text())
    settings = json.loads(Path("config.json").read_text())
    print(json.dumps([run(case, settings) for case in data], indent=2, sort_keys=True))
