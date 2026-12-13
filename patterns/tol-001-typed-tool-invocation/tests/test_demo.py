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
    def test_no_dispatch(self):
        from unittest.mock import patch
        with patch('src.demo.read_order') as spy:
            for case in cases[2:10]:
                run(case,cfg)
            spy.assert_not_called()
    def test_disabled(self):
        self.assertEqual(run(cases[0],dict(cfg,enabled=False))['calls'],0)
    def test_same_id(self):
        self.assertEqual(run(cases[0],dict(cfg,tenant='south',orders=['O-001']))['state'],'shipped')
    def test_missing(self):
        self.assertEqual(run(cases[3],dict(cfg,orders=['O-003']))['status'],'unavailable')
    def test_trailing_newline(self):
        p=dict(cases[0]['proposal'],arguments={'order_id':'O-001'+chr(10)})
        self.assertEqual(run(dict(cases[0],proposal=p),cfg)['calls'],0)
