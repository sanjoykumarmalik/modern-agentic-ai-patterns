from main import detect
import json,unittest,itertools
from pathlib import Path
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestLoop(unittest.TestCase):
    def test_cases(self):
        self.assertEqual([detect(x,cfg)['status'] for x in cases],['loop','loop','input_end','input_end','budget','loop'])
    def test_period(self):
        self.assertEqual(detect(cases[-1],cfg)['period'],3)
    def test_stale(self):
        with self.assertRaises(ValueError):
            detect(cases[3][::-1],cfg)
    def test_unknown(self):
        with self.assertRaises(ValueError):
            detect([['read','',1]],cfg)
    def test_budget(self):
        self.assertEqual(len(detect(cases[4],cfg)['calls']),5)
    def test_paths(self):
        for seq in itertools.product(['primary','backup','find','lookup'],repeat=5):
            canon=['find' if x=='lookup' else x for x in seq]
            stop=next(i for i,x in enumerate(canon) if x in canon[:i])
            r=detect([[x,'',0] for x in seq],cfg)
            self.assertEqual((len(r['calls']),r['first'],r['period']),(stop,canon.index(canon[stop]),stop-canon.index(canon[stop])))
