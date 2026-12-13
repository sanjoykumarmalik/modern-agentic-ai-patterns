import json
import unittest
from itertools import product
from pathlib import Path
from main import audit, verify

C = json.loads(Path("config.json").read_text())
OK = ["cause","feed jam","D8",2]
BAD = ["cause","feed jam","P2",3]


class CitationTests(unittest.TestCase):
    def test_every_pack(self):
        for size in range(1,9):
            for items in product([OK,BAD], repeat=size):
                result = audit(list(items),C)
                self.assertEqual(result["state"], "hold" if BAD in items else "pass")
                self.assertEqual(len(result["checks"]),size)

    def test_modality(self):
        self.assertEqual(verify(BAD,C),"irrelevant")
        self.assertEqual(verify(["possible cause",*BAD[1:]],C),"supported")

    def test_stale(self):
        self.assertEqual(verify([*OK[:3],1],C),"stale")

    def test_opaque(self):
        for ref in ["X5","missing"]:
            self.assertEqual(verify(["cause","motor fault",ref,1],C),"unavailable")

    def test_absent(self):
        self.assertEqual(verify(["cause","feed jam","",0],C),"uncited")

    def test_invalid(self):
        for item in [None,{},[],[[],1,{},None],["cause"," ","D8",2],[*OK[:3],True]]:
            self.assertEqual(verify(item,C),"invalid")

    def test_limits(self):
        for items in [[],[OK]*9,None]:
            self.assertEqual(audit(items,C)["state"],"hold")

    def test_value(self):
        self.assertEqual(verify(["cause","no feed jam","D8",2],C),"mismatch")
