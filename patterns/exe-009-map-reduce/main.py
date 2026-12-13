from pathlib import Path
import json


def combine(expected, packets):
    accepted = {}
    for key, pair in packets:
        if key not in expected or (key in accepted and accepted[key]!=pair):
            return {"state":"review"}
        accepted[key] = pair
    if accepted.keys()!=expected:
        return {"state":"incomplete"}
    missing = sum(x for x,n in accepted.values())
    total = sum(n for x,n in accepted.values())
    return {"state":"complete","missing":missing,"total":total,
            "rate":round(missing/total,4) if total else None}


# excerpt
def report(rows, lost, cfg):
    size = cfg["size"]
    if type(size) is not int or size<1 or len(rows)>cfg["max_rows"]:
        raise ValueError("bounds")
    seen, packets = set(), []
    for key, flag in rows:
        if type(key) is not str or not key or key in seen or type(flag) is not int or flag not in (0,1):
            return {"state":"review"}
        seen.add(key)
    chunks = [rows[i:i+size] for i in range(0,len(rows),size)]
    for index, chunk in enumerate(chunks):
        if index not in lost:
            packets.append((index,(sum(v for k,v in chunk),len(chunk))))
    return combine(set(range(len(chunks))),packets)
# excerpt


if __name__ == "__main__":
    cfg=json.loads(Path("config.json").read_text())
    cases=json.loads(Path("cases.json").read_text())
    print(json.dumps([report(*case,cfg) for case in cases],indent=2))
