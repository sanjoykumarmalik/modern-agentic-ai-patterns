import unittest
from itertools import product
from pathlib import Path
import json
from main import decide

C=json.loads(Path("config.json").read_text())
A=["I42",4,"lead","A","scan7"]


class Review(unittest.TestCase):
    def test_matrix(self):
        for case,rev,actor,choice,src in product(["I42","I41"],[4,3],["lead","asset","bot"],["A","B","unsure"],["scan7","scan8",""]):
            r=decide([case,rev,actor,choice,src],C)
            ok=case=="I42" and rev==4 and actor!="bot" and (choice,src) in [("A","scan7"),("B","scan8")]
            self.assertEqual(r["state"]=="resolved",ok)

    def test_absence(self):
        self.assertEqual(decide(None,C)["state"],"waiting")

    def test_wrong(self):
        self.assertEqual(decide([*A[:4],"scan8"],C)["state"],"check_evidence")

    def test_unsure(self):
        self.assertEqual(decide([*A[:3],"unsure",""],C)["state"],"escalate")

    def test_stale(self):
        self.assertEqual(decide(A,dict(C,revision=5))["state"],"denied")

    def test_invalid(self):
        for x in [[],{},[*A[:4],{}],[A[0],True,*A[2:]]]:
            self.assertEqual(decide(x,C)["state"],"invalid")
