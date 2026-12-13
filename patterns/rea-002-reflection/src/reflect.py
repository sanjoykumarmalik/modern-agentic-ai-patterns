"""Scoped feedback replay. The evaluator's target is held out of the actor."""
from pathlib import Path
from dataclasses import dataclass
import json

ROOT=Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Lesson:
    tenant: str
    layout: str
    rule: str
    expires: int


def actor(rows,rule):
    if rule=="exclude_subtotals":
        rows=[r for r in rows if r["type"]!="subtotal"]
    return sum(r["units"] for r in rows)


def diagnose(rows,output,expected):
    subtotal=sum(r["units"] for r in rows if r["type"]=="subtotal")
    if subtotal and output-expected==subtotal:
        return "possible_double_count"
    return "unknown"


def propose(signal):
    return {"rule":"exclude_subtotals"} if signal=="possible_double_count" else {"rule":"abstain"}


def learn(case,now,critic=propose):
    output=actor(case["rows"],None)
    if output==case["expected"]:
        return None
    signal=diagnose(case["rows"],output,case["expected"])
    p=critic(signal)
    if signal!="possible_double_count" or p!={"rule":"exclude_subtotals"}:
        return None
    if actor(case["rows"],p["rule"])!=case["expected"]:
        return None
    return Lesson(case["tenant"],case["layout"],p["rule"],now+10)


def apply(case,lesson,now):
    scope=(case["tenant"],case["layout"])
    valid=(lesson is not None and now<lesson.expires and lesson.rule=="exclude_subtotals"
           and scope==(lesson.tenant,lesson.layout))
    return actor(case["rows"],lesson.rule if valid else None)


def cases():
    return json.loads((ROOT/"examples/reports.json").read_text())


if __name__=="__main__":
    data=cases()
    lesson=learn(data[0],0)
    for c in data:
        print(c["id"],actor(c["rows"],None),apply(c,lesson,1),c["expected"])
