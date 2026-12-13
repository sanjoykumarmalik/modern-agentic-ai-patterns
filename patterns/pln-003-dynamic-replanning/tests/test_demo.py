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
    def test_old(self):
        self.assertEqual(run(dict(cases[0],event=2),cfg)['status'],'ignore')
    def test_order(self):
        self.assertEqual(run(dict(cases[1],changes=['address','stock']),cfg),expected[1])
    def test_no_quantity(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,quantity=0))
    def test_address_only(self):
        self.assertEqual(run(dict(cases[0],changes=['address']),cfg)['status'],'invalid')
    def test_dependency_order(self):
        from src.demo import DEPS
        seen={'stock','address'}
        for step,deps in DEPS.items():
            self.assertTrue(deps <= seen)
            seen.add(step)
