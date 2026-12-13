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

class Limits(unittest.TestCase):
    def test_limit(self):
        self.assertEqual(run(cases[0], dict(cfg,max_steps=3))['calls'],[])
    def test_scope(self):
        self.assertEqual(run(cases[0], dict(cfg,target='prod'))['status'],'rejected')
    def test_missing_revision(self):
        self.assertEqual(run(dict(cases[0],live=[]),cfg)['status'],'stale')
    def test_invalid_boolean(self):
        self.assertEqual(run(dict(cases[0],groups=1),cfg)['status'],'rejected')
    def test_permutations(self):
        from itertools import permutations
        for seq in permutations(cases[0]['plan']):
            r=run(dict(cases[0],plan=list(seq),approved=list(seq)),cfg)
            self.assertEqual(r['status']=='ready', list(seq)==cases[0]['plan'])
