import unittest,itertools,json
from pathlib import Path
from main import replay
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestCircuit(unittest.TestCase):
    def test_states(self):
        self.assertEqual([replay(x,cfg)['state'] for x in cases],['open','closed','open','open','open','closed'])
    def test_probe(self):
        self.assertEqual(replay(cases[1],cfg)['log'][-3:],['probe','reject','recover'])
    def test_old(self):
        self.assertEqual(replay(cases[3],cfg)['log'][-1],'ignore')
    def test_expiry(self):
        self.assertEqual(replay(cases[4],cfg)['log'][-1],'ignore')
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            replay([[1,'start','a']]*2,cfg)
    def test_order(self):
        with self.assertRaises(ValueError):
            replay([[1,'start','a'],[0,'ok','a']],cfg)
    def test_race(self):
        prefix=cases[0][:4]
        for ids in itertools.permutations('cdefg'):
            for t in (12,13,14):
                r=replay(prefix+[[t,'start',k] for k in ids],cfg)
                self.assertEqual(r['log'].count('probe'),int(t>=13))
                self.assertEqual(r['log'].count('reject'),5-int(t>=13))
