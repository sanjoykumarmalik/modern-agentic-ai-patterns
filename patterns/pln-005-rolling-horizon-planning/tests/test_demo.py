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

class Horizon(unittest.TestCase):
    def test_width_one(self):
        r=run(dict(start=0,windows=[['A'],['B']]),dict(cfg,width=1))
        self.assertEqual(r,dict(status='done',confirmed=[[0,'A'],[1,'B']],forecast=[]))
    def test_last_tick(self):
        self.assertEqual(run(cases[0],dict(cfg,ticks=2))['confirmed'],[[10,'A'],[11,'D']])
    def test_no_boolean(self):
        self.assertEqual(run(dict(cases[0],start=True),cfg)['status'],'invalid')
    def test_bad_width(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,width=0))
    def test_prefix(self):
        full=run(cases[0],cfg)['confirmed']
        for i in range(1,4):
            p=run(dict(cases[0],windows=cases[0]['windows'][:i]),cfg)
            self.assertEqual(p['confirmed'],full[:i])
