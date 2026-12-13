import unittest,json,itertools
from pathlib import Path
from main import simulate,grade,correct
class Tests(unittest.TestCase):
    def test_cases(self):
        out=[simulate(x) for x in json.loads(Path("cases.json").read_text())]
        self.assertEqual([x["cite"] for x in out],["a","a","h"]+[None]*8+["a"])
        self.assertEqual([x["trace"][-1] for x in out],
        "ready ready ready partial conflict blocked miss conflict timeout partial blocked ready".split())
    def test_matrix(self):
        for a,b,n in itertools.product("abcdefghi","abcdefghi",[0,1]):
            calls=[]
            def fetch(route):
                calls.append(route)
                return [b]
            x=correct([a],fetch,n)
            self.assertLessEqual(len(calls),n)
            if a in "aefh" or not n:self.assertFalse(calls)
            if x["cite"]:self.assertIn(x["cite"],"aeh")
            if a=="f" or (a=="d" and b=="e"):self.assertIsNone(x["cite"])
    def test_disjoint(self):
        self.assertEqual(simulate([["d","i"],{},0])["trace"],["partial"])
    def test_cross_conflict(self):
        self.assertEqual(simulate([["d"],{"parent":["e"]},1])["trace"][-1],"conflict")
    def test_regrade(self):
        self.assertIsNone(simulate([["c"],{"registry":["f"]},1])["cite"])
    def test_order(self):
        self.assertEqual(simulate([["a","h"],{},1]),simulate([["h","a"],{},1]))
    def test_budget(self):
        for x in [True,2,-1]:
            with self.assertRaises(ValueError):simulate([[],{},x])
    def test_invalid(self):
        for x in [["z"],["a"]*9,None]:
            with self.assertRaises(ValueError):simulate([x,{},0])
    def test_wrong_route(self):
        self.assertEqual(simulate([["b"],{"registry":["a"]},1])["trace"],["partial","parent","timeout"])
