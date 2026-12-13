import unittest
import json
from pathlib import Path
from itertools import product,permutations
from main import report,combine

C=json.loads(Path("config.json").read_text())


class MapTests(unittest.TestCase):
    def test_partitions(self):
        for flags in product([0,1],repeat=7):
            rows=[[str(i),v] for i,v in enumerate(flags)]
            for size in range(1,9):
                r=report(rows,[],dict(C,size=size))
                self.assertEqual(r,{"state":"complete","missing":sum(flags),"total":7,"rate":round(sum(flags)/7,4)})

    def test_retries(self):
        for order in permutations([(0,(2,2)),(1,(0,1)),(0,(2,2))]):
            self.assertEqual(combine({0,1},order)["rate"],0.6667)

    def test_conflict(self):
        self.assertEqual(combine({0},[(0,(1,1)),(0,(0,1))])["state"],"review")

    def test_duplicate_case(self):
        self.assertEqual(report([["A",1],["A",1]],[],C)["state"],"review")

    def test_empty(self):
        self.assertIsNone(report([],[],C)["rate"])

    def test_gap(self):
        self.assertEqual(report([["A",1]],[0],C)["state"],"incomplete")

    def test_bad(self):
        self.assertEqual(report([["A",True]],[],C)["state"],"review")
        with self.assertRaises(ValueError):report([],[],dict(C,size=0))
