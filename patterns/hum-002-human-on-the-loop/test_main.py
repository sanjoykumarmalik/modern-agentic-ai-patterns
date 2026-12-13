import unittest
import json
from pathlib import Path
from itertools import product
from main import simulate

C=json.loads(Path("config.json").read_text())


class Oversight(unittest.TestCase):
    def test_grid(self):
        for d,h,p in product(range(8),repeat=3):
            r=simulate(d,h,p,C)
            n=2*sum(t<d+h+p for t in [0,5,10,15,20])
            self.assertEqual(r["changed"],n)
            self.assertEqual(r["within_limit"],n<=4)

    def test_equal(self):
        self.assertEqual(simulate(1,2,2,C)["changed"],2)

    def test_absent(self):
        self.assertEqual(simulate(None,0,0,C)["changed"],10)

    def test_zero(self):
        self.assertEqual(simulate(0,0,0,C)["changed"],0)

    def test_partial(self):
        self.assertEqual(simulate(None,0,0,dict(C,limit=9))["changed"],9)

    def test_invalid(self):
        for d in [True,-1,"1"]:
            with self.assertRaises(ValueError):simulate(d,1,1,C)

    def test_no_interval(self):
        with self.assertRaises(ValueError):simulate(1,1,1,dict(C,interval=0))
