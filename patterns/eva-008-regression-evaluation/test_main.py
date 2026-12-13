import json,itertools,unittest
from pathlib import Path
from main import gate
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestGate(unittest.TestCase):
    def test_cases(self):
        self.assertEqual([gate(x,cfg)['decision'] for x in cases],['hold','eligible','hold','hold','hold'])
    def test_positive_delta(self):
        r=gate(cases[0],cfg)
        self.assertEqual((r['delta'],r['blocked']),(2,['negation']))
    def test_persistent(self):
        self.assertEqual(gate(cases[3],cfg)['blocked'],['negation'])
    def test_missing(self):
        for x in [cases[0][1:],cases[0]+cases[0],[['clock',1,False]]]:
            with self.assertRaises(ValueError):
                gate(x,cfg)
    def test_order(self):
        for x in cases:
            self.assertEqual(gate(x,cfg),gate(x[::-1],cfg))
    def test_matrix(self):
        ids=cfg['ids']
        for bits in itertools.product([False,True],repeat=12):
            old,new=bits[:6],bits[6:]
            a={k for k,v in zip(ids,old) if v}
            b={k for k,v in zip(ids,new) if v}
            self.assertEqual(gate(list(zip(ids,old,new)),cfg)['decision']=='eligible',a<b and set(cfg['protected'])<=b)
