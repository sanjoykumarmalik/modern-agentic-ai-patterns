import unittest, json
from src.demo import run
from pathlib import Path
def read(p):
    return json.loads(Path(p).read_text())
cases = read('examples/input.json')
expected = read('examples/expected.json')
cfg = read('config.json')
class TestReplay(unittest.TestCase):
    pass
def replay(i):
    def test(self):
        self.assertEqual(run(cases[i], cfg), expected[i])
    return test
for i in range(len(cases)):
    setattr(TestReplay, 'test_case_%02d' % i, replay(i))

class Persistence(unittest.TestCase):
    def test_reopen(self):
        import sqlite3,tempfile
        from src.demo import DDL,attempt
        with tempfile.TemporaryDirectory() as folder:
            p=folder+'/test.db'
            db=sqlite3.connect(p)
            db.execute(DDL)
            attempt(db,cfg,cases[0][0])
            db.close()
            db=sqlite3.connect(p)
            self.assertEqual(attempt(db,cfg,cases[0][1]),dict(status='replay',receipt=1))
            db.close()
    def test_concurrent(self):
        import sqlite3,tempfile,threading
        from concurrent.futures import ThreadPoolExecutor
        from src.demo import DDL,attempt
        with tempfile.TemporaryDirectory() as folder:
            p=folder+'/race.db'
            db=sqlite3.connect(p)
            db.execute(DDL)
            gate=threading.Barrier(2)
            def call(i):
                conn=sqlite3.connect(p,timeout=5)
                try:
                    gate.wait(timeout=5)
                    return attempt(conn,cfg,cases[1][0])
                finally:
                    conn.close()
            with ThreadPoolExecutor(2) as pool:
                r=list(pool.map(call,range(2)))
            self.assertEqual(sorted(x['status'] for x in r),['created','replay'])
            self.assertEqual(db.execute('SELECT count(*) FROM booking').fetchone()[0],1)
            db.close()
    def test_limit(self):
        with self.assertRaises(ValueError):
            run(cases[1]*5,cfg)
    def test_changed_slot(self):
        self.assertEqual(run(cases[2],cfg)['bookings'],1)
    def test_invalid_slot(self):
        self.assertEqual(run([dict(cases[1][0],slot='S9')],cfg)['bookings'],0)
