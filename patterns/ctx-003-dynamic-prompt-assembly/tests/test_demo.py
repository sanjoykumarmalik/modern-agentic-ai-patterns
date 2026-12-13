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
    def test_exact_size(self):
        n=sum(len(m['content'].encode()) for m in expected[1]['messages'])
        self.assertEqual(run(cases[1],dict(cfg,bytes=n)),expected[1])
        self.assertEqual(run(cases[1],dict(cfg,bytes=n-1))['status'],'size')
    def test_bad_release(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,release='r1'))
    def test_surrogate(self):
        self.assertEqual(run(dict(cases[0],note=chr(0xd800)),cfg)['status'],'invalid')
    def test_order(self):
        self.assertEqual(run(dict(reversed(list(cases[0].items()))),cfg),expected[0])
    def test_role(self):
        self.assertEqual(run(cases[0],cfg)['messages'][0],run(cases[2],cfg)['messages'][0])
