"""Replay three controllers against the same synthetic records."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODES = ("rules", "workflow", "agent")
PROVIDERS = ("legacy", "current")
SCOPE = {"tenant":"T7", "intent":"I42", "slot":"S9"}


def cases():
    return json.loads((ROOT/"examples/cases.json").read_text(encoding="utf-8"))


def run(case, mode, limit=2):
    if mode not in MODES or type(limit) is not int or limit not in (1,2,3):
        raise ValueError("unknown mode or read limit")
    seen, history = [], []
    calls = 0

    def end(reason, receipt=None):
        return dict(reason=reason, receipt=receipt, reads=len(seen),
                    decisions=calls, path=list(seen))

    hint = case["hint"]
    if mode == "workflow" and hint not in PROVIDERS:
        calls += 1
        hint = case["extraction"]  # prerecorded single classification
    route = [hint] if hint in PROVIDERS else []
    route += [p for p in PROVIDERS if p not in route]
    for step in range(limit):
        if mode == "agent":
            calls += 1
            # Keyed by observable history only. No access to future results.
            tool = case["proposals"].get("/".join(history), "stop")
        else:
            tool = route[step] if step < len(route) else "stop"
        if tool == "stop":
            return end("review")
        if tool not in (*PROVIDERS, "directory") or tool in seen:
            return end("denied")
        seen.append(tool)
        reply = case["records"].get(tool)
        if reply is None:
            history.append(tool+"=missing")
            continue
        if tool == "directory":
            if reply not in PROVIDERS:
                return end("invalid_directory")
            history.append("directory="+reply)
            continue
        if not isinstance(reply,dict) or any(reply.get(k)!=v for k,v in SCOPE.items()):
            return end("scope_error")
        receipt = reply.get("receipt")
        if reply.get("state")!="confirmed" or not isinstance(receipt,str) or not receipt.strip():
            return end("invalid_receipt")
        return end("verified",receipt)
    return end("budget")


def summarize(data, mode, limit):
    runs = [run(c,mode,limit) for c in data]
    ok = sum(r["receipt"] is not None and r["receipt"]==c["expected"]
             for r,c in zip(runs,data))
    false = sum(r["receipt"] is not None for r in runs)-ok
    return dict(verified=ok,false=false,review=len(data)-ok-false,
                reads=sum(r["reads"] for r in runs), decisions=sum(r["decisions"] for r in runs))


if __name__=="__main__":
    for limit in (1,2,3):
        for mode in MODES:
            print(limit,mode,summarize(cases(),mode,limit))
