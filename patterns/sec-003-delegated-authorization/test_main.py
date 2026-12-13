import json,itertools,unittest
from pathlib import Path
from main import issue,evaluate
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestMandate(unittest.TestCase):
    def test_cases(self):
        self.assertEqual([evaluate(x,cfg) for x in cases],['eligible','expired','withdrawn','mismatch','refused','refused','expired'])
    def test_parent(self):
        self.assertEqual(issue(cases[0][0],cfg)[-1],60)
    def test_ttl(self):
        self.assertEqual(issue(cases[0][0][:4]+[1,40],cfg)[-1],11)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            issue(cases[0][0][:4]+[1,0],cfg)
    def test_use(self):
        r,u,t,a=cases[0]
        for i in range(6):
            self.assertEqual(evaluate([r,u[:i]+['different']+u[i+1:],t,a],cfg),'mismatch')
    def test_matrix(self):
        for x in itertools.product(['worker','other'],['V17','V18'],['read','assign','summarize'],['cases','other'],[0,55,60],[1,10,20]):
            g=issue(x,cfg)
            valid=list(x[:4])==cases[0][0][:4] and x[4]<60
            self.assertEqual(bool(g),valid)
            if valid:
                self.assertEqual(g[-1]-x[4],min(10,x[5],60-x[4]))
