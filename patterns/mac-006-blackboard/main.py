import json
from pathlib import Path


def eligible(board):
    missing = {"inspection","agreement"} - board.keys()
    if missing:
        return missing
    if board["inspection"] != board["agreement"] and "reconcile" not in board:
        return {"reconcile"}
    return {"assemble"}


# excerpt
def solve(records, cfg):
    board, history, blocked = {}, [], set()
    for _ in range(cfg["limit"]):
        ready = eligible(board) - blocked
        job = next((j for j in cfg["priority"] if j in ready), None)
        if not job:
            break
        history.append(job)
        if job == "assemble":
            chosen = board.get("reconcile",board["inspection"])
            return {"state":"draft","serial":chosen,"history":history}
        value = records.get(job)
        if value not in ("A","B"):
            blocked.add(job)
        else:
            board[job] = value
    return {"state":"review","history":history}
# excerpt


if __name__ == "__main__":
    cfg = json.loads(Path("config.json").read_text())
    cases = json.loads(Path("cases.json").read_text())
    print(json.dumps([solve(case,cfg) for case in cases],indent=2))
