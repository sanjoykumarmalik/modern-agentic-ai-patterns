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

class Gates(unittest.TestCase):
    def test_one_call(self):
        self.assertEqual(run(cases[0],dict(cfg,calls=1)),dict(status='budget',calls=1,card=[]))
    def test_isolation(self):
        self.assertEqual(run(dict(cases[2],draft=['unexpected']),cfg),expected[2])
    def test_duplicate(self):
        self.assertEqual(run(dict(cases[0],lines=cases[0]['lines']+['Response hours: 8']),cfg)['calls'],1)
    def test_newline(self):
        self.assertEqual(run(dict(cases[0],lines=['x'+chr(10)+'y']),cfg)['status'],'invalid')
    def test_bad_cap(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,calls=True))
