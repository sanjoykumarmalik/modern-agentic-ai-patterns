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

class Eligibility(unittest.TestCase):
    def test_disabled(self):
        grants=cfg['permitted']+['legacy.read','order.cancel']
        self.assertEqual(run(cases[0],dict(cfg,permitted=grants)),expected[0])
    def test_no_grants(self):
        self.assertEqual(run(cases[0],dict(cfg,permitted=[]))['status'],'none')
    def test_boundary(self):
        self.assertEqual(run(cases[3],dict(cfg,limit=1))['status'],'ambiguous')
    def test_bad_policy(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,limit=0))
    def test_reordered(self):
        self.assertEqual(run(cases[0],dict(cfg,permitted=cfg['permitted'][::-1])),expected[0])
