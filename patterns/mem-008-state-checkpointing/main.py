import sqlite3,json,tempfile
from pathlib import Path
from contextlib import closing
CFG=json.loads(Path("config.json").read_text())
STEPS=CFG["steps"]

def init(db):
    db.executescript("""
    CREATE TABLE head(run TEXT PRIMARY KEY, schema_id INTEGER,
                      source TEXT, cursor INTEGER);
    CREATE TABLE evidence(run TEXT, pos INTEGER, receipt TEXT,
                          PRIMARY KEY(run,pos));
    INSERT INTO head VALUES('R7',1,'D4',0);
    """)

# core
def advance(db, run, source, pos, receipt, fault="none"):
    if type(pos) is not int or not 0 <= pos < len(STEPS):
        raise ValueError("position")
    if receipt != f"{run}/{source}/{STEPS[pos]}":
        raise ValueError("receipt")
    with db:
        changed = db.execute(
            "UPDATE head SET cursor=cursor+1 WHERE run=? AND source=? "
            "AND schema_id=? AND cursor=?",
            (run, source, CFG["schema"], pos))
        if changed.rowcount != 1:
            raise ValueError("stale")
        if fault == "gap":
            raise RuntimeError("interrupted")
        db.execute("INSERT INTO evidence VALUES(?,?,?)",
                   (run, pos, receipt))
    if fault == "lost_ack":
        raise RuntimeError("interrupted")
# core

def recover(db, run, source, allowed, preference_live):
    if allowed is not True:
        return "deny"
    db.execute("BEGIN")
    try:
        head=db.execute("SELECT schema_id,source,cursor FROM head WHERE run=?",
                        (run,)).fetchone()
        if not head or head[0]!=CFG["schema"]:
            return "review"
        if head[1]!=source:
            return "revalidate"
        n=head[2]
        rows=db.execute("SELECT pos,receipt FROM evidence WHERE run=? ORDER BY pos",
                        (run,)).fetchall()
        if type(n) is not int or not 0<=n<=len(STEPS) or rows!=[
            (i,f"{run}/{source}/{step}") for i,step in enumerate(STEPS[:n])]:
            return "review"
        if n<len(STEPS):
            return STEPS[n]
        return "review_draft" if preference_live is True else "ask_channel"
    finally:
        db.rollback()

def simulate(case):
    count,fault,source,allowed,live=case
    if (type(count) is not int or not 0<=count<=len(STEPS)
        or fault not in ("none","gap","lost_ack") or (count==0 and fault!="none")
        or source not in ("D4","D5") or type(allowed)!=bool or type(live)!=bool):
        raise ValueError("fixture")
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/"case.db"
        with closing(sqlite3.connect(path)) as db:
            init(db)
            for i in range(count):
                try:
                    advance(db,"R7","D4",i,"R7/D4/"+STEPS[i],
                            fault if i==count-1 else "none")
                except RuntimeError:
                    break
        with closing(sqlite3.connect(path)) as db:
            return {"next":recover(db,"R7",source,allowed,live)}

if __name__=="__main__":
    print(json.dumps([simulate(x) for x in json.loads(
        Path("cases.json").read_text())],indent=2))
