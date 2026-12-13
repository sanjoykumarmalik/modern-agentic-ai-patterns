from main import load,lookup,unit
import unittest,itertools
class Cache(unittest.TestCase):
    def setUp(self):
        self.cfg,self.rows=load("config"),load("cases")
    def test_cases(self):
        self.assertEqual([lookup(x,self.cfg).get("answer") for x in self.rows],["Use form R7.","Request an inspection.","Use form W1."]+[None]*6)
    def test_grid(self):
        expected={("east:staff","unused"):"Use form R7.",("east:staff","opened"):"Request an inspection.",("west:staff","unused"):"Use form W1."}
        for s,r,t,i in itertools.product(["east:staff","west:staff","east:guest"],[4,5],[119,120],["unused","opened","unknown"]):
            result=lookup([s,r,t,i,[1,0]],self.cfg)
            self.assertEqual(result.get("answer"),expected.get((s,i)) if r==4 and t==119 else None)
    def test_conflict(self):
        self.cfg["entries"].append(dict(self.cfg["entries"][0],answer="Other"))
        self.assertEqual(lookup(self.rows[0],self.cfg),{"route":"miss"})
    def test_bad_vector(self):
        for v in [[0,0],[True,0],[1],[float("nan"),0],[float("inf"),0]]:
            self.assertIsNone(unit(v))
    def test_threshold(self):
        self.cfg["threshold"]=1
        self.assertEqual(lookup(self.rows[0],self.cfg),{"route":"miss"})
        self.assertEqual(lookup(["east:staff",4,100,"unused",[1,0]],self.cfg)["route"],"hit")
