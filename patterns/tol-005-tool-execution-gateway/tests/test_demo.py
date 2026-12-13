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

class Policies(unittest.TestCase):
    def test_disabled(self):
        self.assertEqual(run(cases[0],dict(cfg,enabled=False))['calls'],0)
    def test_tenant(self):
        self.assertEqual(run(cases[0],dict(cfg,tenant='south'))['status'],'denied')
    def test_revoke(self):
        self.assertEqual(run(cases[0],dict(cfg,version=4))['status'],'review')
    def test_bad_counter(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,ceiling=-1))
    def test_timeout_last_slot(self):
        self.assertEqual(run(dict(cases[8],used=1),cfg),dict(status='reconcile',calls=1,used=2))
