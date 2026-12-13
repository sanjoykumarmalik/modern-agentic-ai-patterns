"""Single-intent, ordered event replay. Input events are already authenticated."""
from dataclasses import dataclass, replace
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class State:
    run: str = "new"
    effect: str = "unsubmitted"
    session: str = "open"
    receipt: str = ""
    owner: str = "none"


def apply(s, event):
    if event == "close":
        return replace(s, session="closed")
    if event == "admit" and s.run == "new":
        return replace(s, run="active",owner="runtime")
    if event == "propose" and s.run == "active":
        return replace(s, run="awaiting")
    if event == "deny" and s.run == "awaiting":
        return replace(s, run="stopped",owner="none")
    if event == "authorize" and s.run == "awaiting":
        return replace(s, run="authorized")
    if event == "dispatch" and s.run == "authorized":
        return replace(s, run="waiting",effect="unknown")
    if event == "timeout" and s.run == "waiting":
        return replace(s, run="reconciling")
    if event == "handoff" and s.run == "reconciling":
        return replace(s,run="handed_off",owner="operations")
    if event == "cancel" and s.run in ("active","awaiting","authorized","waiting","reconciling"):
        return replace(s,run="cancelled",owner="operations" if s.effect=="unknown" else "none")
    if event.startswith("receipt:"):
        _, intent, number = event.split(":")
        if intent!="I42" or not number.strip():
            raise ValueError("invalid receipt")
        if s.effect=="confirmed" and number==s.receipt:
            return s
        if s.effect=="unknown":
            terminal=s.run if s.run in ("cancelled","handed_off") else "done"
            return replace(s,run=terminal,effect="confirmed",receipt=number,owner="none")
    raise ValueError("illegal event "+event)


def replay(events):
    s=State()
    trace=[s]
    for event in events:
        s=apply(s,event)
        trace.append(s)
    return trace


def fixtures():
    return json.loads((ROOT/"examples/traces.json").read_text(encoding="utf-8"))


if __name__=="__main__":
    for name,events in fixtures().items():
        print(name,replay(events)[-1])
