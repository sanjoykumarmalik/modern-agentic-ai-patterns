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

class Bounds(unittest.TestCase):
    def test_negative(self):
        self.assertEqual(run(dict(cases[0],start=-1),cfg)['status'],'range')
    def test_zero(self):
        self.assertEqual(run(dict(cases[0],count=0),cfg)['status'],'range')
    def test_clock(self):
        self.assertEqual(run(dict(cases[0],now=-1),cfg)['status'],'invalid')
    def test_unknown_path(self):
        self.assertEqual(run(dict(cases[0],handle='/log'),cfg)['status'],'denied')
    def test_scope_first(self):
        self.assertEqual(run(dict(cases[2],start=99,version='other'),cfg)['status'],'denied')
