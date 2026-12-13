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

class Strict(unittest.TestCase):
    def test_duplicate_escape(self):
        raw=cases[0]['raw'][:-1]+',"' + chr(92)+'u0071ueue":"access"}'
        self.assertEqual(run(dict(cases[0],raw=raw),cfg)['status'],'syntax')
    def test_bad_config(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,version='v2'))
    def test_bad_raw(self):
        self.assertEqual(run(dict(cases[0],raw={}),cfg)['status'],'invalid')
    def test_boundary(self):
        n=len(cases[0]['raw'].encode())
        self.assertEqual(run(cases[0],dict(cfg,max_bytes=n)),expected[0])
        self.assertEqual(run(cases[0],dict(cfg,max_bytes=n-1))['status'],'size')
    def test_array(self):
        self.assertEqual(run(dict(cases[0],raw='[]'),cfg)['status'],'schema')
