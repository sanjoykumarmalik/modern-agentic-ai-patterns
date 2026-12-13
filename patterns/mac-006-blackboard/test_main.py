import unittest
import json
from itertools import permutations,product
from pathlib import Path
from main import solve,eligible

C=json.loads(Path("config.json").read_text())


class BoardTests(unittest.TestCase):
    def test_all_orders(self):
        for order in permutations(C["priority"]):
            for x,y,z in product(["A","B",None],repeat=3):
                r=solve(dict(inspection=x,agreement=y,reconcile=z),dict(C,priority=order))
                complete=bool(x and y and (x==y or z))
                self.assertEqual(r["state"]=="draft",complete)
                if complete:
                    self.assertEqual(r["serial"],x if x==y else z)
                self.assertEqual(len(r["history"]),len(set(r["history"])))

    def test_gap(self):
        self.assertEqual(eligible({"inspection":"A"}),{"agreement"})

    def test_conflict(self):
        self.assertEqual(eligible({"inspection":"A","agreement":"B"}),{"reconcile"})

    def test_ignored(self):
        r=solve(dict(inspection="A",agreement="A",reconcile="B"),C)
        self.assertEqual(r["serial"],"A")
        self.assertNotIn("reconcile",r["history"])

    def test_limit(self):
        self.assertEqual(solve(dict(inspection="A",agreement="A"),dict(C,limit=2))["state"],"review")

    def test_invalid(self):
        self.assertEqual(solve(dict(inspection="A",agreement="B",reconcile="C"),C)["state"],"review")

    def test_no_spin(self):
        self.assertEqual(solve({},C)["history"],["inspection","agreement"])
