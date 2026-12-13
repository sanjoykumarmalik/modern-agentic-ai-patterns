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

class Snapshots(unittest.TestCase):
    def test_reverse(self):
        self.assertEqual(run(dict(cases[0],entries=cases[0]['entries'][::-1]),cfg),expected[0])
    def test_new_epoch(self):
        self.assertEqual(run(cases[1],dict(cfg,epoch=8))['status'],'stale')
    def test_revoke(self):
        self.assertEqual(run(cases[0],dict(cfg,grants=[]))['tools'],[])
    def test_bad_size(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,page_size=0))
    def test_two_items(self):
        self.assertEqual(run(cases[0],dict(cfg,page_size=2))['tools'],[['order',2],['parcel',1]])
