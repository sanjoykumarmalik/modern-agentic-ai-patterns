def decide(scope, purpose, allowed, rows, required):
    if purpose not in allowed:
        return "deny"
    result = {}
    for tenant, field, ref, fresh in rows:
        if tenant == scope and field in allowed[purpose] and fresh:
            if field in result:
                return "resolve conflict"
            result[field] = ref
    return result if set(required) <= set(result) else "insufficient"

if __name__ == "__main__":
    import json
    from pathlib import Path
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(json.dumps(decide(*row["inputs"]), sort_keys=True))
