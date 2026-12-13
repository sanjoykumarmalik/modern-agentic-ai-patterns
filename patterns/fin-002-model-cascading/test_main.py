from main import cascade,load
import unittest,itertools
class Checks(unittest.TestCase):
    def setUp(self):
        self.p,self.r=load("config"),load("cases")
    def test_replay(self):
        results=[cascade(x,self.p) for x in self.r]
        self.assertEqual([x["route"] for x in results],"first second review restricted budget budget unavailable budget first".split())
        self.assertEqual(sum(x["units"] for x in results),32)
        self.assertEqual(sum(x["calls"] for x in results),10)
    def test_grid(self):
        for ok,permit,units,ms,good in itertools.product([False,True],[False,True],[1,2,9,10],[299,300,1099,1100],[False,True]):
            row=["net 30","net 30" if ok else "net 90","net 30" if good else "net 60",permit,units,ms]
            result=cascade(row,self.p)
            start=units>=2 and ms>=300
            escalate=start and not ok and permit and units==10 and ms==1100
            self.assertEqual(result["calls"],int(start)+int(escalate))
            self.assertEqual(result["answer"] is not None,(start and ok) or (escalate and good))
            self.assertLessEqual(result["units"],units)
    def test_semantic_limit(self):
        self.assertEqual(cascade(self.r[-1],self.p)["answer"],"net 60")
        self.assertNotEqual(cascade(self.r[-1],self.p)["answer"],"review required")
    def test_no_partial_match(self):
        self.assertEqual(cascade(["net 300","net 30",None,True,10,1100],self.p)["route"],"review")
    def test_bad_budget(self):
        self.assertEqual(cascade(["net 30","net 30",None,True,True,900],self.p)["route"],"invalid")
    def test_repaired(self):
        from main import strict
        rr=[strict(row,self.p) for row in self.r]
        self.assertEqual(sum(x["units"] for x in rr),30)
        self.assertEqual(sum(x["calls"] for x in rr),9)
        self.assertIsNone(rr[-1]["answer"])
