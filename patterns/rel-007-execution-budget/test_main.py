from main import settle
import json,itertools,unittest
from pathlib import Path
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestBudget(unittest.TestCase):
    def test_refund(self):
        self.assertEqual(settle(cases[0],cfg)['left'],[1,100,50,10])
    def test_pending(self):
        self.assertEqual(settle(cases[1],cfg),dict(log=['pending'],left=[2,400,250,100]))
    def test_denied(self):
        self.assertEqual(settle(cases[2],cfg)['left'],cfg['limits'])
    def test_step(self):
        self.assertEqual(settle(cases[5],cfg)['log'][-1],'denied')
    def test_breach(self):
        self.assertEqual(settle(cases[6],cfg)['left'][-1],-10)
    def test_bad(self):
        with self.assertRaises(ValueError):
            settle([[[True,1,1],None]],cfg)
    def test_matrix(self):
        for x in itertools.product(range(4),repeat=6):
            h,u=list(x[:3]),list(x[3:])
            r=settle([[h,u]],{'limits':[1,2,2,2]})
            if max(h)>2:
                self.assertEqual(r,dict(log=['denied'],left=[1,2,2,2]))
            else:
                self.assertEqual(r['left'],[0]+[2-n for n in u])
                self.assertEqual(r['log']==['breach'],any(a>b for a,b in zip(u,h)))
