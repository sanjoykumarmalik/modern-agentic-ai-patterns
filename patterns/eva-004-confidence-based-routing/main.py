"""Route fields using separately labeled calibration bands."""
import json
from pathlib import Path

# excerpt
def route(row, cfg):
    score, valid, cohort = row
    if type(score) is not int or not 0 <= score <= 100:
        raise ValueError("score must be an integer from 0 to 100")
    if type(valid) is not bool or type(cohort) is not str:
        raise ValueError("invalid context")
    if not valid:
        return "correct"
    if cohort != cfg["cohort"]:
        return "review_scope"
    for floor, count, errors in cfg["bands"]:
        if score >= floor:
            if count < cfg["minimum"]:
                return "review_sparse"
            if errors*10000 > count*cfg["max_bps"]:
                return "review_risk"
            return "accept"
    return "review_scope"

def evaluate(rows, cfg):
    routes = []
    wrong = 0
    for score, valid, cohort, error in rows:
        if type(error) is not bool:
            raise ValueError("invalid reference")
        result = route((score, valid, cohort), cfg)
        routes.append(result)
        wrong += int(result == "accept" and error)
    return dict(routes=routes, accepted=routes.count("accept"),
                escaped=wrong, total=len(routes))
# excerpt

if __name__ == "__main__":
    def read(name):
        return json.loads(Path(name+".json").read_text())
    print(json.dumps(evaluate(read("cases"),read("config")),indent=2))
