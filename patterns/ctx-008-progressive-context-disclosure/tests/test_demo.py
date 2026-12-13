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

class Disclosure(unittest.TestCase):
    def test_one(self):
        self.assertEqual(run(cases[0],dict(cfg,reads=1))['status'],'budget')
    def test_hidden(self):
        self.assertEqual(run(dict(cases[0],permitted=['X']),cfg)['outline'],[])
    def test_unknown(self):
        self.assertEqual(run(dict(cases[0],choices=['Z']),cfg),expected[2])
    def test_bad_config(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,reads=False))
    def test_unavailable(self):
        self.assertEqual(run(cases[5],cfg)['evidence'],[])
