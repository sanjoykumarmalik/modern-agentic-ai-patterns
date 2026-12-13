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

class Episodes(unittest.TestCase):
    def test_same_action_tie(self):
        a=cases[0]['episodes'][0]
        self.assertEqual(run(dict(cases[0],episodes=[dict(a,id='E9'),a]),cfg),expected[0])
    def test_unknown(self):
        a=cases[0]['episodes'][0]
        self.assertEqual(run(dict(cases[0],episodes=[dict(a,outcome='unknown')]),cfg)['status'],'none')
    def test_different_symptom(self):
        self.assertEqual(run(dict(cases[0],symptom='duplicate'),cfg)['status'],'none')
    def test_bad_policy(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,max_age=-1))
    def test_order(self):
        self.assertEqual(run(dict(cases[0],episodes=cases[0]['episodes'][::-1]),cfg),expected[0])
