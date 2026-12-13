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

class Controls(unittest.TestCase):
    def test_window(self):
        self.assertEqual(run(cases[0],dict(cfg,window=11)),dict(status='reject',reason='window',minutes=12))
    def test_budget_config(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,margin=-1))
    def test_revision_change(self):
        self.assertEqual(run(cases[0],dict(cfg,revision=5))['reason'],'stale')
    def test_deletions(self):
        ops=cases[0]['steps']
        for i in range(5):
            self.assertEqual(run(dict(cases[0],steps=ops[:i]+ops[i+1:]),cfg)['status'],'reject')
    def test_bad_action(self):
        self.assertEqual(run(dict(cases[0],steps=[{}]),cfg)['reason'],'operation')
