import unittest
from itertools import permutations,product
from pathlib import Path
import json
from main import dispatch,join

C=json.loads(Path("config.json").read_text())
R=[[x,"yes",1] for x in dispatch(C)]


class FanTests(unittest.TestCase):
    def test_matrix(self):
        for states in product(["yes","no",None],repeat=4):
            rows=[[k,v,1] for k,v in zip(dispatch(C),states) if v]
            expected="review" if None in states[:3] else "blocked" if "no" in states[:3] else "ready"
            for order in permutations(rows):
                self.assertEqual(join(order,C)["state"],expected)

    def test_boundary(self):
        self.assertEqual(join(R[:2]+[["terms","yes",5]],C)["missing"],["terms"])

    def test_duplicate(self):
        self.assertEqual(join(R+R,C),join(R,C))

    def test_conflict(self):
        self.assertEqual(join(R+[["kit","no",2]],C)["state"],"review")

    def test_unknown(self):
        self.assertEqual(join(R+[["extra","no",1]],C)["state"],"review")

    def test_optional(self):
        self.assertEqual(join(R[:3]+[["estimate","no",1]],C)["state"],"ready")

    def test_bound(self):
        self.assertEqual(join(R*4,C)["state"],"review")
