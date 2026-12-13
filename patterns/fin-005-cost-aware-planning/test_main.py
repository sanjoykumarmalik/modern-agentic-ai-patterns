from main import choose,load
import unittest,itertools
class Plans(unittest.TestCase):
    def setUp(self):
        self.cfg=load("config")
    def test_trace(self):
        self.assertEqual([choose(x,self.cfg)["plan"] for x in load("cases")],
            "lookup direct direct direct hold manual direct direct".split())
    def test_grid(self):
        for percent,cap,can in itertools.product(range(101),[8,9,14,15],[False,True]):
            r=choose([percent,cap,1200,95,can],self.cfg)
            expected="hold" if cap<9 else "lookup" if can and cap>=15 and percent<50 else "direct"
            self.assertEqual(r["plan"],expected)
            self.assertLessEqual(r.get("reserve",0),cap)
    def test_tail_even_when_zero(self):
        self.assertEqual(choose([0,9,1200,95,True],self.cfg)["plan"],"direct")
    def test_invalid(self):
        for x in [[],[101,20,30000,90,True],[0,20,30000,90,1]]:
            self.assertEqual(choose(x,self.cfg)["plan"],"invalid")
    def test_amount(self):
        self.assertEqual(choose(load("cases")[0],self.cfg),dict(plan="lookup",expected_hundredths=600,reserve=15))
