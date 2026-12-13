import json
import sqlite3
from pathlib import Path

def setup(db):
    db.execute("CREATE TABLE cases(id INTEGER PRIMARY KEY, revision INTEGER, "
               "identity TEXT, address TEXT)")
    with db:
        db.execute("INSERT INTO cases VALUES(1,0,NULL,NULL)")

def write(db, event):
    if type(event) is not list or len(event)!=3:
        return "invalid"
    role, version, result = event
    if (role not in ("identity","address") or type(version) is not int
            or not 0 <= version <= 2 or result not in ("pass","fail")):
        return "invalid"
    sql = ("UPDATE cases SET "+role+"=?,revision=revision+1 "
           "WHERE id=1 AND revision=? AND "+role+" IS NULL")
    with db:
        changed = db.execute(sql,(result,version)).rowcount
    return "applied" if changed==1 else "conflict"

def run(x, cfg):
    if (type(cfg["max_events"]) is not int or not 1<=cfg["max_events"]<=8
            or type(x) is not list or not 1<=len(x)<=cfg["max_events"]):
        raise ValueError("bad replay length")
    db = sqlite3.connect(":memory:")
    try:
        setup(db)
        outcomes = [write(db,event) for event in x]
        v,i,a = db.execute("SELECT revision,identity,address FROM cases").fetchone()
        return dict(outcomes=outcomes,revision=v,identity=i,address=a,
                    ready=i=="pass" and a=="pass")
    finally:
        db.close()

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
