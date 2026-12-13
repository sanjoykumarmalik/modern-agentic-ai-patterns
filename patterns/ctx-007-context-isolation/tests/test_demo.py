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
    def test_requests(self):
        from unittest.mock import patch
        from src.demo import replay
        with patch('src.demo.replay',wraps=replay) as spy:
            run(cases[0],cfg)
            self.assertEqual([c.args[0] for c in spy.call_args_list],[{'body':r['body']} for r in cases[0]])
    def test_preflight(self):
        from unittest.mock import patch
        with patch('src.demo.replay') as spy:
            run(cases[5],cfg)
            spy.assert_not_called()
    def test_bad_label(self):
        self.assertEqual(run([cases[0][0],dict(cases[0][1],result={'finding':[]})],cfg)['status'],'blocked')
    def test_no_sentinels(self):
        for case in cases:
            text=json.dumps(run(case,cfg))
            self.assertNotIn('Amber',text)
            self.assertNotIn('Birch',text)
    def test_release(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,release='v3'))
