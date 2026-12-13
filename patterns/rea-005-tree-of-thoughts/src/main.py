import json

def validate(case):
    rows = case["allowed"]
    if type(rows) is not list or not 1 <= len(rows) <= 8:
        raise ValueError("jobs")
    for row in rows:
        if type(row) is not list or len(row)>8 or any(
                type(s) is not int or not 1 <= s <= 24 for s in row):
            raise ValueError("slot")
    return rows

# excerpt
def search(rows, propose, width, budget):
    if type(width) is not int or not 1 <= width <= 8:
        raise ValueError("width")
    if type(budget) is not int or not 1 <= budget <= 64:
        raise ValueError("budget")
    frontier = [()]
    history, calls = [], 0
    for depth, allowed in enumerate(rows):
        children = set()
        for path in frontier:
            if calls >= budget:
                return None, "budget", calls, history
            calls += 1
            options = propose(path, depth)
            if type(options) is not list or len(options) > 8:
                continue
            for slot in options:
                if type(slot) is int and slot in allowed and slot not in path:
                    children.add(path + (slot,))
        frontier = sorted(children, key=lambda p: (sum(p), p))[:width]
        history.append(frontier)
        if not frontier:
            return None, "empty", calls, history
    return frontier[0], "proposal", calls, history
# end

def run(case, cfg):
    rows = validate(case)
    def propose(path,depth):
        return case["draws"].get(",".join(map(str,path)))
    path,status,calls,history = search(rows,propose,cfg["width"],cfg["budget"])
    greedy = search(rows,propose,1,cfg["budget"])[0]
    def exact(path):
        if len(path)==len(rows):
            return path
        for s in sorted(set(rows[len(path)])-set(path)):
            found=exact(path+(s,))
            if found:
                return found
        return None
    return dict(path=path,status=status,calls=calls,levels=history,
                greedy=greedy,feasible=exact(()) is not None)

if __name__ == "__main__":
    import sys
    from pathlib import Path
    path = Path(sys.argv[1] if len(sys.argv)>1 else "examples/input.json")
    data = json.loads(path.read_text())
    settings = json.loads(Path("config.json").read_text())
    print(json.dumps([run(case, settings) for case in data], indent=2, sort_keys=True))
