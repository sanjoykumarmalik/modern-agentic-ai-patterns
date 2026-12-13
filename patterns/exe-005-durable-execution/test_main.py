from main import experiment,resume,store
from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3
import unittest

C={"run":"I42-v1","payload":"D8+terms26","versions":["model-1","prompt-2","packet-3"]}


class Recovery(unittest.TestCase):
    def test_boundary(self):
        for where in ["prepared","published","recorded"]:
            self.assertEqual(experiment(where),{"exit":23,"history":2,"receipts":1})

    def test_normal(self):
        self.assertEqual(experiment("none")["exit"],0)

    def test_retries(self):
        with TemporaryDirectory() as t:
            for _ in range(10):
                self.assertEqual(resume(Path(t),C,"none"),{"history":2,"receipts":1})

    def test_conflict(self):
        with TemporaryDirectory() as t:
            resume(Path(t),C,"none")
            with self.assertRaises(ValueError):
                resume(Path(t),dict(C,payload="changed"),"none")

    def test_independent(self):
        with TemporaryDirectory() as t:
            resume(Path(t),C,"none")
            self.assertEqual(resume(Path(t),dict(C,run="I42-v2"),"none"),{"history":4,"receipts":2})

    def test_receiver_conflict(self):
        with TemporaryDirectory() as t:
            db=sqlite3.connect(Path(t)/"receiver.db")
            db.execute("create table ledger(id text primary key,value text)")
            store(db,C["run"],"old")
            db.close()
            with self.assertRaises(ValueError):resume(Path(t),C,"none")

    def test_retired_schema(self):
        from contextlib import closing
        import json
        with TemporaryDirectory() as t:
            folder = Path(t)
            old = ["model-1", "prompt-2", "packet-2"]
            with closing(sqlite3.connect(folder/"history.db")) as db:
                db.execute("create table ledger(id text primary key,value text)")
                store(db,C["run"]+"/prepare",json.dumps([old,C["payload"]],separators=(",",":")))
            with self.assertRaisesRegex(ValueError, "unsupported"):
                resume(folder,dict(C,versions=old),"none")
            with self.assertRaisesRegex(ValueError, "different payload"):
                resume(folder,C,"none")
            with closing(sqlite3.connect(folder/"receiver.db")) as db:
                self.assertEqual(db.execute("select count(*) from ledger").fetchone()[0],0)
            with closing(sqlite3.connect(folder/"history.db")) as db:
                self.assertEqual(db.execute("select count(*) from ledger").fetchone()[0],1)

    def test_version_drift(self):
        for i in range(3):
            with self.subTest(component=i), TemporaryDirectory() as t:
                versions = C["versions"].copy()
                versions[i] = "unknown"
                with self.assertRaisesRegex(ValueError,"unsupported"):
                    resume(Path(t),dict(C,versions=versions),"none")
