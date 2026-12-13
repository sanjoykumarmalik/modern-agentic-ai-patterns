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

class Sessions(unittest.TestCase):
    def test_lifetime(self):
        self.assertEqual(run(cases[0],dict(ttl=2))[-1],['clarify',None])
    def test_invalid_config(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(ttl=True))
    def test_fresh_state(self):
        run(cases[0],cfg)
        self.assertEqual(run(cases[8],cfg),[['clarify',None]])
    def test_no_transcript(self):
        self.assertEqual(run([['bad']],cfg),[['invalid',None]])
    def test_two_sessions(self):
        a,b=cases[0]
        self.assertEqual(run([a,[1,'north','ana','s2','select','O2'],b],cfg)[-1],['resolved','O1'])
