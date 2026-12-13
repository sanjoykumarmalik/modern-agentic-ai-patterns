"""Synthetic, read-only booking reconciliation. No network or model calls."""
import argparse
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
POLICIES = ("lookup", "fixed", "routed")
TOOLS = ("index", "legacy", "current")
TARGET = {"tenant": "T7", "intent": "I42", "slot": "S9"}


def cases():
    return json.loads((ROOT / "examples/cases.json").read_text(encoding="utf-8"))


def choose(policy, trace):
    if not trace:
        return "index"
    if policy == "lookup":
        return None
    if policy == "fixed":
        return next((t for t in TOOLS if t not in [x["tool"] for x in trace]), None)
    if policy == "routed":
        hint = trace[0]["hint"]
        if hint in TOOLS[1:] and len(trace) == 1:
            return hint
        return None
    raise ValueError(policy)


def run(case, policy, limit=2, selector=choose):
    if policy not in POLICIES or type(limit) is not int or not 1 <= limit <= 3:
        raise ValueError("Invalid policy or read limit")
    trace = []

    def finish(reason, receipt=None):
        return dict(case=case["id"], policy=policy, reads=len(trace), trace=trace,
                    status="CONFIRMED" if receipt else "REVIEW", reason=reason,
                    receipt=receipt)

    while len(trace) < limit:
        # Only the observations already collected go to the selector.
        tool = selector(policy, [dict(item) for item in trace])
        if tool is None:
            return finish("no_next_read")
        if tool not in TOOLS or any(item["tool"] == tool for item in trace):
            return finish("blocked_proposal")
        reply = case["responses"].get(tool, {})
        if not isinstance(reply, dict):
            reply = {"state": "malformed"}
        state = reply.get("state", "missing")
        hint = reply.get("hint") if tool == "index" else None
        trace.append(dict(tool=tool, state=state, hint=hint))
        if state == "confirmed":
            receipt = reply.get("receipt")
            if not all(reply.get(k) == v for k, v in TARGET.items()):
                return finish("scope_or_intent_mismatch")
            if not isinstance(receipt, str) or not receipt.strip():
                return finish("invalid_receipt")
            return finish("matched_receipt", receipt)
        if state not in ("missing", "pending", "timeout"):
            return finish("invalid_response")
    return finish("read_limit")


def evaluate(data, limit=2):
    for policy in POLICIES:
        rows = [run(case, policy, limit) for case in data]
        verified = sum(bool(row["receipt"]) and row["receipt"] == c["expected"]
                       for row, c in zip(rows, data))
        confirmed = sum(row["status"] == "CONFIRMED" for row in rows)
        reads = sum(row["reads"] for row in rows)
        ratio = f"{reads / verified:.2f}" if verified else "n/a"
        print(f"{policy}: verified={verified}/{len(data)} false={confirmed-verified} "
              f"review={len(data)-confirmed} reads={reads} reads/verified={ratio}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, choices=(1, 2, 3), default=2)
    parser.add_argument("--case", choices=[c["id"] for c in cases()])
    parser.add_argument("--policy", choices=POLICIES, default="routed")
    args = parser.parse_args()
    if args.case:
        case = next(c for c in cases() if c["id"] == args.case)
        print(json.dumps(run(case, args.policy, args.limit), indent=2))
    else:
        evaluate(cases(), args.limit)
