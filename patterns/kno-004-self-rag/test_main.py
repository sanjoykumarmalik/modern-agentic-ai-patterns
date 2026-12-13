import unittest,json,itertools
from pathlib import Path
from main import decide,simulate,probability
class Tests(unittest.TestCase):
    def test_replay(self):
        rows=json.loads(Path("cases.json").read_text())
        self.assertEqual([simulate(x)[0] for x in rows],"select skip select budget review review review review review select".split())
    def test_matrix(self):
        for p,r,b,rel,s,u in itertools.product([.2,.6,.9],[True,False],[0,1],[True,False],["full","partial","none"],range(1,6)):
            calls=[]
            def fetch():
                calls.append(1)
                return [["P1","Approval before release",rel,s,u]]
            result=decide([p,1-p],r,b,fetch)
            active=r or p>=.6
            self.assertEqual(len(calls),int(active and b))
            self.assertEqual(result[0]=="select",bool(active and b and rel and s=="full"))
    def test_bad_mass(self):
        for p in [[0,0],[True,0],[float("nan"),.1],[-1,1],[1,1]]:
            with self.assertRaises(ValueError):probability(p)
    def test_low_mass(self):
        self.assertAlmostEqual(probability([.03,.02]),.6)
    def test_bad_id(self):
        with self.assertRaises(ValueError):simulate([[1,0],True,1,[["X","x",True,"full",4]]])
    def test_limit(self):
        self.assertEqual(simulate([[1,0],True,1,[[]]*4]),["review",None])
    def test_budget(self):
        with self.assertRaises(ValueError):simulate([[1,0],True,2,[]])
    def test_mismatch(self):
        self.assertEqual(simulate([[1,0],True,1,[["P1","Wrong",True,"full",5]]]),["review",None])
    def test_duplicate(self):
        self.assertEqual(simulate([[1,0],True,1,[["P1","Approval before release",True,"full",3]]*2]),["select","P1"])
