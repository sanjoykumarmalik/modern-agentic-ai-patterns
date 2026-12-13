import json
from pathlib import Path

FIELDS = {"cause", "possible cause", "closure evidence"}


# excerpt
def verify(claim, cfg):
    if not isinstance(claim, list) or len(claim) != 4:
        return "invalid"
    field, value, ref, version = claim
    if any(type(x) is not str for x in (field, value, ref)):
        return "invalid"
    if field not in FIELDS or not value.strip() or type(version) is not int:
        return "invalid"
    if not ref:
        return "uncited"
    row = cfg["passages"].get(ref)
    if not row or row[0] != cfg["scope"]:
        return "unavailable"
    if row[1] != version:
        return "stale"
    if row[2] != field:
        return "irrelevant"
    return "supported" if row[3] == value else "mismatch"
# excerpt


def audit(claims, cfg):
    if not isinstance(claims, list) or not 1 <= len(claims) <= 8:
        return {"state":"hold", "checks":["invalid"]}
    checks = [verify(c, cfg) for c in claims]
    return {"state":"pass" if all(x == "supported" for x in checks) else "hold",
            "checks":checks}


if __name__ == "__main__":
    config = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([audit(c, config) for c in cases], indent=2))
