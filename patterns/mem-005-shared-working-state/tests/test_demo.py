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

class Concurrent(unittest.TestCase):
    def test_race(self):
        from src.demo import setup,write
        from concurrent.futures import ThreadPoolExecutor
        import sqlite3,threading,tempfile
        with tempfile.TemporaryDirectory() as d:
            path=d+'/cases.db'
            db=sqlite3.connect(path)
            setup(db)
            gate=threading.Barrier(2)
            def submit(event):
                c=sqlite3.connect(path)
                try:
                    gate.wait(timeout=5)
                    return write(c,event)
                finally:
                    c.close()
            with ThreadPoolExecutor(2) as pool:
                r=list(pool.map(submit,cases[0][:2]))
            self.assertEqual(sorted(r),['applied','conflict'])
            loser=cases[0][r.index('conflict')]
            self.assertEqual(write(db,[loser[0],1,'pass']),'applied')
            self.assertEqual(db.execute('SELECT revision,identity,address FROM cases').fetchone(),(2,'pass','pass'))
            db.close()
    def test_length(self):
        with self.assertRaises(ValueError):
            run([],cfg)
    def test_extra(self):
        self.assertEqual(run([['identity',0,'pass','x']],cfg)['revision'],0)
    def test_negative(self):
        self.assertFalse(run([['identity',0,'fail'],['address',1,'pass']],cfg)['ready'])
    def test_no_overwrite(self):
        self.assertEqual(run([['identity',0,'fail'],['identity',1,'pass']],cfg)['identity'],'fail')
