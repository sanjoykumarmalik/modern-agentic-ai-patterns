from main import report,load
import unittest,itertools
class Value(unittest.TestCase):
    def setUp(self):
        self.r,self.c=load("cases"),load("config")
    def test_report(self):
        out=report(self.r,self.c)
        self.assertEqual(out["lean"],dict(cents=150,cases=4,verified=1,pending=1,ratio="150"))
        self.assertEqual(out["assisted"],dict(cents=140,cases=4,verified=3,pending=1,ratio="140/3"))
    def test_replay(self):
        self.assertEqual(report(self.r*2,self.c),report(self.r[::-1],self.c))
    def test_conflict(self):
        with self.assertRaises(ValueError):report(self.r+[self.r[0][:-1]+["failed"]],self.c)
    def test_missing(self):
        with self.assertRaises(ValueError):report(self.r[:-1],self.c)
    def test_grid(self):
        for states in itertools.product(["success","failed","reopened","pending"],repeat=4):
            rows=[r[:-1]+[s] for r,s in zip(self.r,states)]
            v=report(rows,{"lean":20})["lean"]
            self.assertEqual(v["verified"],states.count("success"))
            self.assertEqual(v["pending"],states.count("pending"))
            self.assertEqual(v["cents"],150)
            self.assertEqual(v["ratio"] is None,"success" not in states)
    def test_bad_cost(self):
        self.r[0][2]=-1
        with self.assertRaises(ValueError):report(self.r,self.c)
