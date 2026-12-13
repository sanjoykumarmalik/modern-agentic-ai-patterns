"""Offline component lab. The selector is a deterministic model double."""
from dataclasses import dataclass
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Scope:
    tenant: str
    intent: str
    slot: str
    allowed: tuple[str, ...]


@dataclass(frozen=True)
class View:
    goal: str
    instruction: str
    hint: str | None
    tried: tuple[str, ...]
    remaining: int


def assemble(scope, case, tried, remaining):
    # Do not send account keys, old status or a full conversation to the selector.
    hint = case["session"].get("hint")
    return View("locate_receipt", "route-v1", hint if hint in scope.allowed else None,
                tuple(tried), remaining)


def propose(view):
    # In the two-source demo, a missing hint defaults to legacy.
    for source in (view.hint, "legacy", "current"):
        if source and source not in view.tried:
            return {"action": "read", "source": source}
    return {"action": "stop"}


def validate(scope, record):
    if record is None:
        return "missing"
    if not isinstance(record, dict):
        return "invalid_record"
    if any(record.get(k) != getattr(scope, k) for k in ("tenant", "intent", "slot")):
        return "scope_mismatch"
    receipt = record.get("receipt")
    if (record.get("state") != "confirmed" or not isinstance(receipt, str)
            or not receipt.strip()):
        return "invalid_record"
    return "matched"


def run(case, selector=propose, limit=2, permission=lambda source: True):
    if type(limit) is not int or limit not in (1, 2):
        raise ValueError("Use one or two reads")
    scope = Scope("T7", "I42", "S9", ("legacy", "current"))
    tried, events = [], []
    locale = case["profile"].get("language")
    language = locale if locale in ("en", "fr") else "en"

    def finish(reason, receipt=None):
        return dict(status="CONFIRMED" if receipt else "REVIEW", receipt=receipt,
                    language=language, reason=reason, reads=len(tried), events=events)

    while len(tried) < limit:
        view = assemble(scope, case, tried, limit - len(tried))
        proposal = selector(view)
        if proposal == {"action": "stop"}:
            return finish("selector_stopped")
        if (not isinstance(proposal, dict) or set(proposal) != {"action", "source"}
                or proposal["action"] != "read"):
            return finish("bad_proposal")
        source = proposal["source"]
        if source not in scope.allowed or source in tried or not permission(source):
            return finish("read_denied")
        tried.append(source)
        # A fixture stands in for a scoped request built from the trusted Scope.
        record = case["ledger"].get(source)
        verdict = validate(scope, record)
        events.append({"step": len(tried), "source": source, "verdict": verdict})
        if verdict == "matched":
            return finish(verdict, record["receipt"])
        if verdict != "missing":
            return finish(verdict)
    return finish("budget_spent")


def cases():
    return json.loads((ROOT / "examples/cases.json").read_text(encoding="utf-8"))


if __name__ == "__main__":
    data = cases()
    selected = sys.argv[1:] or list(data)
    for key in selected:
        print(json.dumps({key: run(data[key])}, ensure_ascii=False))
