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

class Checks(unittest.TestCase):
    def test_permute(self):
        from itertools import permutations
        for rows in permutations(cases[1]):
            self.assertEqual(run(list(rows),cfg),expected[1])
    def test_denied_content(self):
        self.assertEqual(run(cases[0]+[dict(cases[0][0],allowed=False,text=None)],cfg),expected[0])
    def test_cap(self):
        self.assertEqual(run(cases[0],dict(cfg,slots=1))['status'],'budget')
    def test_bad_access(self):
        self.assertEqual(run([dict(cases[0][0],allowed=1)],cfg)['status'],'invalid')
    def test_hidden_higher(self):
        self.assertEqual(run(cases[0]+[dict(cases[0][1],tenant='south',seq=10)],cfg),expected[0])
