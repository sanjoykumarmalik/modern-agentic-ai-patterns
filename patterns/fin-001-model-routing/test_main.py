from main import load,route
import unittest,itertools
class Routing(unittest.TestCase):
    def setUp(self):
        self.p,self.r=load("config"),load("cases")
    def test_routes(self):
        self.assertEqual([route(r,self.p)["route"] for r in self.r],
            "compact wide wide wide hold hold hold compact".split())
    def test_fixed(self):
        ans=[route(x,{"wide":self.p["wide"]}) for x in self.r]
        self.assertEqual(sum(x.get("units",0) for x in ans),32)
        self.assertEqual(sum(x.get("units",0) for x in map(lambda r:route(r,self.p),self.r)),28)
    def test_grid(self):
        for task,tier,size,q,ms,u in itertools.product(["tag","compare"],["public","internal"],[2000,2001],[90,98],[300,800],[2,8]):
            row=[task,tier,size,q,ms,u]
            small=task=="tag" and tier=="public" and size==2000 and q==90
            wide=q==90 and ms==800 and u==8
            self.assertEqual(route(row,self.p)["route"],"compact" if small else "wide" if wide else "hold")
    def test_tie(self):
        self.p["alpha"]=self.p["compact"]
        self.assertEqual(route(self.r[0],self.p)["route"],"alpha")
    def test_invalid(self):
        for row in [[],None,["tag","public",True,90,300,8]]:
            self.assertEqual(route(row,self.p)["route"],"invalid")
    def test_unknown(self):
        for row in [["other","public",100,0,900,8],["tag","secret",100,0,900,8]]:
            self.assertEqual(route(row,self.p)["route"],"hold")
