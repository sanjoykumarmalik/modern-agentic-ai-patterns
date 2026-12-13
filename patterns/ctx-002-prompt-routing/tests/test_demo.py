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

class Releases(unittest.TestCase):
    def test_disabled(self):
        self.assertEqual(run(cases[0],dict(cfg,enabled=['damage'])),dict(status='disabled',template=None,ask=None))
    def test_unknown_release(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,version='v3'))
    def test_extra_promise(self):
        self.assertEqual(run(dict(cases[0],answer=dict(ask='delivery_date',refund=True)),cfg)['status'],'mismatch')
    def test_bad_label(self):
        self.assertEqual(run(dict(cases[0],label=[]),cfg)['status'],'unavailable')
    def test_repeated_config(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,enabled=['late','late']))
