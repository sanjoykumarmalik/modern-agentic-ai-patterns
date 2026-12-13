from main import load,summarize
import unittest,itertools
class Trace(unittest.TestCase):
    def setUp(self):
        self.r,self.c=load("cases"),load("config")
    def test_coverage(self):
        result=summarize(self.r,self.c)
        self.assertEqual(result["a"],dict(elapsed=900,uncovered=110))
        self.assertEqual(result["b"],dict(elapsed=790,uncovered=140))
    def test_permutations(self):
        for r in itertools.permutations(self.r):
            self.assertEqual(summarize(r,self.c),summarize(self.r,self.c))
    def test_gaps(self):
        for i,j in itertools.product(range(11),repeat=2):
            r=[["t","p",None,"gateway",0,10],["t","a","p","model",0,i],["t","b","p","lookup",j,10]]
            self.assertEqual(summarize(r,self.c)["p"]["uncovered"],max(0,j-i))
    def test_corrupt(self):
        for column,value in [(0,"other"),(1,"a"),(2,"missing"),(3,"raw text"),(4,0),(5,999)]:
            r=load("cases")
            r[2][column]=value
            with self.assertRaises(ValueError):summarize(r,self.c)
    def test_cycle(self):
        with self.assertRaises(ValueError):summarize(self.r+[["t1","z","z","model",0,0]],self.c)
    def test_missing(self):
        with self.assertRaises(ValueError):summarize(self.r[1:],self.c)
