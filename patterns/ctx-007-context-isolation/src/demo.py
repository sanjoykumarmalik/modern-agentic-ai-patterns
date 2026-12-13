import json
from pathlib import Path

def payload(row):
    return {"body": row["body"]}

def run(x, cfg):
    def stop(reason):
        return dict(status=reason, exports=[])

    if cfg["release"] != "v2" or type(cfg["tenant"]) is not str or not cfg["tenant"]:
        raise ValueError("bad release binding")
    if type(x) is not list or len(x) != 2:
        return stop("invalid")
    jobs = {}
    for r in x:
        if type(r) is not dict or set(r) != {"tenant","release","doc","body","result"}:
            return stop("invalid")
        if r["tenant"] != cfg["tenant"] or r["release"] != cfg["release"]:
            return stop("denied")
        if (r["doc"] not in ("A","B") or r["doc"] in jobs
                or type(r["body"]) is not str or not r["body"].strip()
                or len(r["body"]) > 500):
            return stop("invalid")
        jobs[r["doc"]] = r

    exports = []
    for doc in sorted(jobs):
        request = payload(jobs[doc])
        answer = replay(request, jobs[doc]["result"])
        if answer is None:
            return stop("unavailable")
        if (type(answer) is not dict or set(answer) != {"finding"}
                or answer["finding"] not in ("present","absent","unclear")):
            return stop("blocked")
        exports.append({"doc":doc,"finding":answer["finding"]})
    status = "review" if any(e["finding"] == "unclear" for e in exports) else "complete"
    return dict(status=status, exports=exports)

def replay(request, recorded):
    if set(request) != {"body"}:
        raise ValueError("unexpected context")
    return recorded

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
