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

class Protected(unittest.TestCase):
    def test_exact(self):
        n=expected[0]['bytes']
        self.assertEqual(run(cases[0],dict(bytes=n)),expected[0])
        self.assertEqual(run(cases[0],dict(bytes=n-1)),dict(status='budget',record=None,bytes=n))
    def test_bad_config(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(bytes=True))
    def test_repeat_rejection(self):
        self.assertEqual(run(cases[0]+[cases[0][5]],cfg)['status'],'conflict')
    def test_oversize(self):
        self.assertEqual(run([cases[0][0]]*101,cfg)['status'],'invalid')
    def test_new_proposal(self):
        self.assertEqual(run(cases[0]+[['date','2027-01-14']],cfg)['record']['date'],['proposed','2027-01-14',8])
