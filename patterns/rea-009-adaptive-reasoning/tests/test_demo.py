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

class Boundaries(unittest.TestCase):
    def test_cap(self):
        self.assertEqual(run(cases[0],dict(units=2,extra=2))['reason'],'budget')
    def test_bad_flag(self):
        self.assertEqual(run(dict(cases[0],note=1),cfg)['units'],0)
    def test_bad_budget(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(units=True,extra=2))
    def test_untrusted_label(self):
        self.assertEqual(run(dict(cases[0],first=['access']),cfg)['reason'],'unavailable')
    def test_unused_response(self):
        self.assertEqual(run(dict(cases[1],focused='junk'),cfg),expected[1])
