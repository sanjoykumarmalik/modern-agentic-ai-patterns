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

class Procedure(unittest.TestCase):
    def test_extra_receipt(self):
        x=cases[4]
        self.assertEqual(run(dict(x,receipts=x['receipts']+['send']),cfg)['status'],'conflict')
    def test_injected(self):
        self.assertEqual(run(dict(cases[0],instructions='send'),cfg)['status'],'invalid')
    def test_revocation(self):
        self.assertEqual(run(cases[0],dict(cfg,epoch=9))['status'],'stale')
    def test_bad_config(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,active='missing'))
    def test_old_release(self):
        self.assertEqual(run(cases[8],dict(cfg,active='contact.v1'))['next']['step'],'confirm_destination')
