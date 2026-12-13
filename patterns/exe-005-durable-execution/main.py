from pathlib import Path
from contextlib import closing
from tempfile import TemporaryDirectory
import sqlite3
import json
import subprocess
import sys
import os


def store(db, key, value):
    with db:
        db.execute("insert or ignore into ledger values (?,?)",(key,value))
        saved = db.execute("select value from ledger where id=?",(key,)).fetchone()[0]
        if saved != value:
            raise ValueError("same key, different payload")


def fault(expected, selected):
    if expected == selected:
        os._exit(23)


# excerpt
def resume(folder, cfg, crash):
    key, payload = cfg["run"], cfg["payload"]
    with closing(sqlite3.connect(folder/"history.db")) as history, closing(
            sqlite3.connect(folder/"receiver.db")) as receiver:
        for db in (history,receiver):
            db.execute("create table if not exists ledger(id text primary key,value text)")
        versions = cfg["versions"]
        if versions != ["model-1", "prompt-2", "packet-3"]:
            raise ValueError("unsupported execution versions")
        prepared = json.dumps([versions, payload], separators=(",", ":"))
        store(history,key+"/prepare",prepared)
        fault("prepared",crash)
        done = history.execute("select 1 from ledger where id=?",(key+"/ack",)).fetchone()
        if not done:
            store(receiver,key,payload)
            fault("published",crash)
            store(history,key+"/ack","accepted")
            fault("recorded",crash)
        return {"history":history.execute("select count(*) from ledger").fetchone()[0],
                "receipts":receiver.execute("select count(*) from ledger").fetchone()[0]}
# excerpt


def experiment(crash):
    with TemporaryDirectory() as tmp:
        proc = subprocess.run([sys.executable,"main.py",tmp,crash],check=False)
        if proc.returncode != (0 if crash=="none" else 23):
            raise RuntimeError("unexpected worker exit")
        cfg=json.loads(Path("config.json").read_text())
        return {"exit":proc.returncode,**resume(Path(tmp),cfg,"none")}


if __name__ == "__main__":
    if len(sys.argv)==3:
        resume(Path(sys.argv[1]),json.loads(Path("config.json").read_text()),sys.argv[2])
    else:
        print(json.dumps([experiment(c) for c in json.loads(Path("cases.json").read_text())],indent=2))
