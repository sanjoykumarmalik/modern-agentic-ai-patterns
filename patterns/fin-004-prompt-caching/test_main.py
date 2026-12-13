from main import Meter,load
import unittest,itertools
class Prefix(unittest.TestCase):
    def setUp(self):
        self.cfg,self.rows=load("config"),load("cases")
        self.m=Meter(self.cfg)
    def test_bill(self):
        rr=[self.m.invoke(x) for x in self.rows]
        self.assertEqual([x["mode"] for x in rr],"write read write write write write regular".split())
        self.assertEqual(sum(x["charge"] for x in rr),224)
        self.assertEqual(sum(x["baseline"] for x in rr),216)
        self.assertEqual(sum(x["calls"] for x in rr),7)
    def test_grid(self):
        for t,s,m,p,q in itertools.product([9,10],["east","west"],["m1","m2"],["Policy P4 returns guide","Policy  P4 returns guide"],["new","old"]):
            meter=Meter(self.cfg)
            meter.invoke(self.rows[0])
            self.assertEqual(meter.invoke([t,s,m,p,q])["mode"]=="read",t==9 and s=="east" and m=="m1" and p==self.rows[0][3])
    def test_clock(self):
        self.m.invoke(self.rows[-1])
        with self.assertRaises(ValueError):self.m.invoke(self.rows[0])
    def test_same_question(self):
        self.m.invoke(self.rows[0])
        self.assertEqual(self.m.invoke(self.rows[0])["calls"],1)
    def test_reuse(self):
        rows=[self.m.invoke([t]+self.rows[0][1:]) for t in range(7)]
        self.assertEqual(sum(r["charge"] for r in rows),156)
