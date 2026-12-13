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

class Coverage(unittest.TestCase):
    def test_subsets(self):
        keys=expected[1]['leaves']
        for mask in range(128):
            p=[k for i,k in enumerate(keys) if mask & (1<<i)]
            r=run(dict(cases[1],passed=p),cfg)
            self.assertEqual(r['status']=='complete',mask==127)
            self.assertEqual('A' in r['open'],mask & 7 != 7)
            self.assertEqual('B' in r['open'],mask & 120 != 120)
    def test_reverse(self):
        self.assertEqual(run(dict(cases[1],passed=cases[1]['passed'][::-1]),cfg),expected[1])
    def test_boolean(self):
        with self.assertRaises(ValueError):
            run(cases[1],dict(limit=True))
    def test_bad_key(self):
        self.assertEqual(run(dict(cases[0],passed=[{}]),cfg)['status'],'invalid')
    def test_bad_scope(self):
        self.assertEqual(run(dict(cases[1],manifest=[['A/B','local']]),cfg)['status'],'invalid')
