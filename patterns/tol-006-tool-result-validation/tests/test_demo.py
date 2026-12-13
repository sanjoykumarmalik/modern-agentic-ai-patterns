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

class Quality(unittest.TestCase):
    def test_at_now(self):
        self.assertEqual(run(cases[0],dict(cfg,now=95,age=0))['status'],'verified')
    def test_changed_binding(self):
        self.assertEqual(run(cases[0],dict(cfg,account='C02'))['record'],None)
    def test_bad_clock(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,now=False))
    def test_error_body(self):
        self.assertEqual(run(dict(ok=False,data='untrusted text'),cfg)['status'],'upstream')
    def test_missing_field(self):
        obj=cases[0]['data'].copy()
        del obj['request']
        self.assertEqual(run(dict(ok=True,data=obj),cfg)['status'],'schema')
