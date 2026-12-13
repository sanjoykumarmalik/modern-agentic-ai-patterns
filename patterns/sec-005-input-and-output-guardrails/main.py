"""Offline guardrail decision replay. Verdicts come from trusted adapters."""
import json
from pathlib import Path

# excerpt
def decide(row, cfg):
    ingress, egress, approved = row
    def result(route, generated=False):
        return dict(route=route, generated=generated, release=route=="release")
    if ingress == "block":
        return result("block_input")
    if ingress != "allow":
        return result("review_input")
    if egress == "block":
        return result("block_output",True)
    if egress != "allow":
        return result("review_output",True)
    if cfg["requires_review"] is not False and approved is not True:
        return result("await_approval",True)
    return result("release",True)
# excerpt

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps([decide(x,load("config")) for x in load("cases")],indent=2))

def screen(message, draft, inspect, approve, cfg):
    """Callbacks are trusted infrastructure. Only release carries text."""
    def check(stage, value):
        if type(value) is not str or not value.strip() or len(value)>400:
            return 'block'
        try:
            return inspect(stage,value)
        except TimeoutError:
            return None
    a=check('input',message)
    b=consent=None
    text=None
    if a=='allow':
        text=draft(message)
        b=check('output',text)
        if b=='allow' and cfg['requires_review']:
            consent=approve(text)
    outcome=decide([a,b,consent],cfg)
    return outcome, text if outcome['release'] else None
