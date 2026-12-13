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

class Timeline(unittest.TestCase):
    def test_order(self):
        self.assertEqual(run(cases[1][::-1],cfg),expected[1])
    def test_before(self):
        self.assertEqual(run(cases[1],dict(cfg,day=19)),expected[0])
    def test_invalid_withdraw(self):
        self.assertEqual(run([dict(cases[1][2],until=21)],cfg)['status'],'invalid')
    def test_invalid_day(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,day=False))
    def test_never_reactivate(self):
        self.assertEqual(run(cases[0],dict(cfg,day=36))['status'],'expired')
