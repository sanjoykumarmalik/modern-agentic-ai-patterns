import json
from pathlib import Path

GRANTS = {("north","ana"):{"O1","O2"}, ("north","ben"):{"O1"},
          ("south","ana"):{"O1"}}

def run(x, cfg):
    ttl = cfg["ttl"]
    if type(ttl) is not int or ttl < 1:
        raise ValueError("bad lifetime")
    if type(x) is not list or not 1 <= len(x) <= 20:
        raise ValueError("bad scenario")
    memory, results, last = {}, [], -1
    for turn in x:
        if type(turn) is not list or len(turn)!=6:
            results.append(["invalid",None])
            continue
        now, tenant, actor, session, op, arg = turn
        if (type(now) is not int or now<0 or now<last
                or any(type(v) is not str or not v.strip() or len(v)>32
                       for v in (tenant,actor,session))):
            results.append(["invalid",None])
            continue
        last = now
        scope = (tenant,actor,session)
        grants = GRANTS.get((tenant,actor),set())
        entry = memory.get(scope)
        if entry and now >= entry[1]:
            del memory[scope]
            entry = None
        if not grants:
            memory.pop(scope,None)
            results.append(["denied",None])
        elif op=="select":
            memory.pop(scope,None)
            if type(arg) is not str or arg not in grants:
                results.append(["denied",None])
            else:
                memory[scope] = (arg,now+ttl)
                results.append(["remembered",None])
        elif op=="clear" and arg is None:
            memory.pop(scope,None)
            results.append(["cleared",None])
        elif op=="use" and arg is None:
            if entry and entry[0] in grants:
                results.append(["resolved",entry[0]])
            else:
                memory.pop(scope,None)
                results.append(["clarify",None])
        else:
            memory.pop(scope,None)
            results.append(["invalid",None])
    return results

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
