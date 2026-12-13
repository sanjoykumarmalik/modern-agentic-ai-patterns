import unittest,json,itertools
from pathlib import Path
from main import simulate
cfg=json.loads(Path('config.json').read_text())
cases=json.loads(Path('cases.json').read_text())
class TestRetry(unittest.TestCase):
    def test_states(self):
        self.assertEqual([simulate(x,cfg)['status'] for x in cases],['success','stop','reconcile','deadline','exhausted','deadline','success'])
    def test_floor(self):
        self.assertEqual(simulate(cases[0],cfg)['starts'],[0,90])
    def test_exact(self):
        self.assertEqual(simulate(['lookup',100,1,[['ok',100,0]]],cfg)['status'],'success')
    def test_invalid(self):
        with self.assertRaises(ValueError):
            simulate(['lookup',300,1,[['busy',1,-1]]],cfg)
    def test_unknown(self):
        self.assertEqual(simulate(['lookup',300,1,[['other',1,0]]],cfg)['status'],'stop')
    def test_matrix(self):
        for op,budget,seed in itertools.product(['lookup','submit'],range(0,601,10),range(10)):
            r=simulate([op,budget,seed,[['busy',50,20]]*3],cfg)
            self.assertLessEqual(r['elapsed'],budget)
            self.assertLessEqual(len(r['starts']),3 if op=='lookup' else 1)
            for t in r['starts']:
                self.assertLessEqual(t+100,budget)
            for a,b in zip(r['starts'],r['starts'][1:]):
                self.assertGreaterEqual(b-a,70)
