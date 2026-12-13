import json
import re
from pathlib import Path

ALIASES = {"procedure":"procedure", "cause":"cause", "why":"cause",
           "closure":"closure", "sign-off":"closure"}


# excerpt
def split(question, limit):
    if not isinstance(question, str) or not 1 <= len(question) <= 160:
        raise ValueError("question")
    parts = re.split(r"\s*,\s*|\s+and\s+", question.strip().lower())
    if any(token not in ALIASES for token in parts):
        raise ValueError("unknown clause")
    needs = list(dict.fromkeys(ALIASES[t] for t in parts))
    if type(limit) is not int or not 1 <= len(needs) <= limit <= 3:
        raise ValueError("read budget")
    return needs
# excerpt


def run(question, unavailable, config):
    try:
        needs = split(question, config["max_reads"])
    except ValueError:
        return {"state":"clarify", "reads":0}
    slots = {}
    for key in needs:
        refs = [] if key in unavailable else config["records"].get(key, [])
        slots[key] = refs[0] if len(refs) == 1 else None
    return {"scope":config["scope"], "slots":slots, "reads":len(needs),
            "state":"covered" if all(slots.values()) else "review"}


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([run(q, fail, cfg) for q, fail in cases], indent=2))
