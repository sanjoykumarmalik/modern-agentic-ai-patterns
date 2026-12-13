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

class Safety(unittest.TestCase):
    def test_order(self):
        from itertools import permutations
        for seq in permutations(cases[0]['tasks']):
            self.assertEqual(run(dict(cases[0],tasks=list(seq)),cfg),expected[0])
    def test_limit(self):
        self.assertEqual(run(cases[0],dict(limit=3))['waves'],[])
    def test_bad_name(self):
        self.assertEqual(run(dict(cases[0],inputs=['bad/path']),cfg)['status'],'invalid')
    def test_bad_source(self):
        self.assertEqual(run(dict(cases[0],inputs=[{}]),cfg)['status'],'invalid')
    def test_multiple_roots(self):
        self.assertEqual(run(dict(cases[1],tasks=cases[1]['tasks'][:2]),cfg)['waves'],[['clean','rates']])
