"""Offline illustration. All times are synthetic monotonic offsets in ms."""
from collections import Counter
import json
import re

def project(raw):
    """Only an instrumented adapter may supply these fields."""
    call = raw["call"]
    n, start, end = (raw[k] for k in ("attempt", "start_ms", "end_ms"))
    outcome = raw["outcome"]
    if not isinstance(call, str) or not re.fullmatch(r"c[0-9]{3}", call):
        raise ValueError("bad local call reference")
    if any(type(i) is not int for i in (n, start, end)):
        raise ValueError("integer required")
    if not (1 <= n <= 3 and 0 <= start <= end <= 60000):
        raise ValueError("outside teaching bounds")
    if outcome not in ("ok", "timeout", "invalid", "denied"):
        raise ValueError("unknown outcome")
    if raw["tool"] != "slots.v2":
        raise ValueError("unknown tool")
    return dict(call=call, tool="slots.v2", attempt=n, start_ms=start,
                end_ms=end, outcome=outcome)

def close_call(call, events, expected):
    """expected comes from an independent dispatch ledger for a closed call."""
    if type(expected) is not int or not 1 <= expected <= 3:
        raise ValueError("invalid dispatch count")
    by_number = {}
    for raw in events:
        event = project(raw)
        if event["call"] != call:
            raise ValueError("mixed calls")
        n = event["attempt"]
        if n in by_number and event != by_number[n]:
            raise ValueError("conflicting receipt")
        by_number[n] = event
    if set(by_number) - set(range(1, expected + 1)):
        raise ValueError("unexpected attempt")
    if len(by_number) != expected:
        return {"call": call, "status": "gap"}
    ordered = [by_number[i] for i in range(1, expected + 1)]
    for left, right in zip(ordered, ordered[1:]):
        if left["end_ms"] > right["start_ms"]:
            raise ValueError("overlap")
        if left["outcome"] != "timeout":
            raise ValueError("retry after terminal")
    elapsed = ordered[-1]["end_ms"] - ordered[0]["start_ms"]
    active = sum(e["end_ms"] - e["start_ms"] for e in ordered)
    return dict(call=call, status=ordered[-1]["outcome"], attempts=expected,
                retries=expected-1, active_ms=active, gap_ms=elapsed-active,
                elapsed_ms=elapsed, outcomes=dict(Counter(e["outcome"] for e in ordered)))

def receipt(call, n, start, end, outcome):
    return dict(call=call, tool="slots.v2", attempt=n, start_ms=start,
                end_ms=end, outcome=outcome, request="PRIVATE", error="PRIVATE")

def samples():
    yield "c001", 2, [receipt("c001", 1, 0, 800, "timeout"),
                      receipt("c001", 2, 900, 1040, "ok")]
    yield "c002", 1, [receipt("c002", 1, 0, 120, "ok")]
    yield "c003", 1, [receipt("c003", 1, 0, 90, "invalid")]
    yield "c004", 2, [receipt("c004", 1, 0, 800, "timeout")]

if __name__ == "__main__":
    for key, count, rows in samples():
        print(json.dumps(close_call(key, rows, count), sort_keys=True))
