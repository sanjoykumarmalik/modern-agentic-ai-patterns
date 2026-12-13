from main import lookup,load
from itertools import product
import unittest

class Isolation(unittest.TestCase):
    def setUp(self):
        self.c,self.jobs,self.cache=load("config"),load("cases"),{}
    def read(self,j):
        return lookup(j,self.c,self.cache)
    def test_routes(self):
        rows=[self.read(x) for x in self.jobs]
        self.assertEqual([r["route"] for r in rows],["read","read","hit","hold","hold","hold","hold","read"])
        self.assertEqual([r.get("value") for r in rows],["Dock A","Dock B","Dock A",None,None,None,None,"Dock A"])
    def test_matrix(self):
        valid={("s1","east",4,"7"):"Dock A",("s1","east",4,"9"):"Dock C",("s2","west",2,"7"):"Dock B"}
        for j in product(["s1","s2","gone"],["east","west"],[2,4,5],["7","9","0"]):
            self.assertEqual(self.read(list(j)).get("value"),valid.get(j))
    def test_revoke(self):
        self.read(self.jobs[0])
        del self.c["members"]["s1"]
        self.assertEqual(self.read(self.jobs[0]),{"route":"hold"})
    def test_moved_cache_entry(self):
        self.read(self.jobs[0])
        self.cache[("west","s2",2,"7")]=next(iter(self.cache.values()))
        self.assertEqual(self.read(self.jobs[1]),{"route":"hold"})
    def test_bad_input(self):
        for j in [None,[],{},["s1","east",4.0,"7"],["s1","east",4,7]]:
            self.assertEqual(self.read(j),{"route":"hold"})
