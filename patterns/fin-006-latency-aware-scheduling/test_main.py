from main import schedule,load
import unittest,itertools
class Windows(unittest.TestCase):
    def setUp(self):
        self.c=load("config")
    def test_modes(self):
        self.assertEqual([schedule(r,self.c)["mode"] for r in load("cases")],"parallel core core defer serial core defer parallel".split())
    def test_grid(self):
        for t,k,allowed in itertools.product(range(1301),range(3),[True,False]):
            r=schedule([1300,1300-t,k,allowed],self.c)
            expected="defer" if k==0 or t<650 else "parallel" if allowed and k==2 and t>=800 else "serial" if allowed and t>=1200 else "core"
            self.assertEqual(r["mode"],expected)
            if expected!="defer":
                self.assertEqual(r["planned_ms"]+r["slack_ms"],t)
                self.assertGreaterEqual(r["slack_ms"],0)
    def test_protect_tail(self):
        self.c["validate"]+=1
        self.assertEqual(schedule([650,0,1,False],self.c)["mode"],"defer")
    def test_expired(self):
        self.assertEqual(schedule([10,11,2,True],self.c)["mode"],"defer")
    def test_bad(self):
        for r in [[100,-1,1,True],[True,0,1,False],[900,0,1,1]]:
            self.assertEqual(schedule(r,self.c)["mode"],"invalid")
