import unittest
import json
from pathlib import Path
from itertools import product
from main import debate

C=json.loads(Path("config.json").read_text())
A=["confirmed","D8"]
B=["ruled_out","R1"]
P=["possible","P2"]
M=["confirmed","P2"]


class DebateTests(unittest.TestCase):
    def test_pairs(self):
        items=[list(x) for x in product(["possible","confirmed","ruled_out"],["D8","R1","P2","X"])]
        for a,b in product(items,repeat=2):
            r=debate([a,b],C)
            valid={tuple(x) for x in [a,b] if x in [A,B]}
            self.assertEqual(r.get("claim"),next(iter(valid))[0] if len(valid)==1 else None)
            self.assertEqual(r["objections"],debate([b,a],C)["objections"][::-1])

    def test_cross(self):
        self.assertEqual(debate([M,A],C)["objections"],["stands","unsupported"])

    def test_conflict(self):
        self.assertEqual(debate([A,B],C)["state"],"review")

    def test_possible(self):
        self.assertEqual(debate([P,P],C)["objections"],["insufficient"]*2)

    def test_shared_error(self):
        self.assertEqual(debate([M,M],C)["state"],"review")

    def test_shape(self):
        for bad in [None,[],[A],[A,B,P],[A,[{},None]]]:
            self.assertEqual(debate(bad,C),{"state":"review"})
