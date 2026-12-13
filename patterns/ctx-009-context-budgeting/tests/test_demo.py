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

class Capacity(unittest.TestCase):
    def test_output_grows(self):
        self.assertEqual(run(cases[0],dict(cfg,output=36))['status'],'overflow')
    def test_bad_guard(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,guard=False))
    def test_exact_required(self):
        self.assertEqual(run(cases[0],dict(cfg,window=85))['slack'],0)
    def test_negative_cost(self):
        self.assertEqual(run(dict(cases[0],optional=[['a',-1]]),cfg)['status'],'invalid')
    def test_unfit_does_not_stop(self):
        self.assertEqual(run(cases[0],cfg)['kept'],['history','example'])
