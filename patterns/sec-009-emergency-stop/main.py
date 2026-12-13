"""One serial authority. Commands are already authorized by the fixture driver."""
import json
from pathlib import Path

# excerpt
class Gate:
    def __init__(self, cfg):
        self.epoch = cfg.copy()
        self.stopped = set()
        self.tickets = {}
        self.done = set()

    def step(self, row):
        op, scope, intent = row
        if scope not in self.epoch:
            return "unknown_scope"
        key = (scope, intent)
        if op in ("stop", "resume"):
            if (scope in self.stopped) == (op=="stop"):
                return "unchanged"
            self.epoch[scope] += 1
            if op == "stop":
                self.stopped.add(scope)
                return "stopped"
            self.stopped.remove(scope)
            return "resumed"
        if op not in ("admit","commit"):
            return "invalid"
        if key in self.done:
            return "already_done"
        if scope in self.stopped:
            return "held"
        if op == "admit":
            if key in self.tickets:
                return "duplicate"
            self.tickets[key] = self.epoch[scope]
            return "admitted"
        if self.tickets.get(key) != self.epoch[scope]:
            return "fenced"
        self.done.add(key)
        return "committed"
# excerpt

def load(name):
    return json.loads(Path(name+".json").read_text())
if __name__=="__main__":
    gate=Gate(load("config"))
    print(json.dumps([gate.step(x) for x in load("cases")],indent=2))
