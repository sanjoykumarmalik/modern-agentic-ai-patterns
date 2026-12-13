import json
import sqlite3
from pathlib import Path

DDL = """CREATE TABLE IF NOT EXISTS booking(
  id INTEGER PRIMARY KEY, tenant TEXT NOT NULL, actor TEXT NOT NULL,
  intent TEXT NOT NULL, slot TEXT NOT NULL,
  UNIQUE(tenant, actor, intent), UNIQUE(tenant, slot))"""

def attempt(db, cfg, x):
    def reply(status, receipt=None):
        return dict(status=status, receipt=receipt)

    if (type(x) is not dict or set(x)!={"key","slot","fault"}
            or x["key"] not in ("K1","K2") or x["slot"] not in ("S1","S2")
            or x["fault"] not in (None,"before","after")):
        return reply("invalid")
    if x["fault"]=="before":
        return reply("unknown")
    binding = (cfg["tenant"],cfg["actor"],x["key"])
    with db:
        db.execute("BEGIN IMMEDIATE")
        prior = db.execute(
            "SELECT id,slot FROM booking WHERE tenant=? AND actor=? AND intent=?",
            binding).fetchone()
        if prior:
            if prior[1]!=x["slot"]:
                return reply("conflict")
            return reply("replay",prior[0])
        found = db.execute("SELECT 1 FROM booking WHERE tenant=? AND slot=?",
                           (cfg["tenant"],x["slot"])).fetchone()
        if found:
            return reply("occupied")
        cur = db.execute("INSERT INTO booking(tenant,actor,intent,slot) VALUES(?,?,?,?)",
                         binding+(x["slot"],))
        receipt = cur.lastrowid
    if x["fault"]=="after":
        return reply("unknown")
    return reply("created",receipt)

def run(x, cfg):
    if type(x) is not list or not 1 <= len(x) <= 8:
        raise ValueError("bad scenario")
    db = sqlite3.connect(":memory:")
    try:
        db.execute(DDL)
        outcomes = [attempt(db,cfg,a) for a in x]
        return dict(outcomes=outcomes,
                    bookings=db.execute("SELECT count(*) FROM booking").fetchone()[0])
    finally:
        db.close()

if __name__ == "__main__":
    def load(name):
        return json.loads(Path(name + ".json").read_text())
    print(json.dumps([run(x, load("config")) for x in load("examples/input")]))
