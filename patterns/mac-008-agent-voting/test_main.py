import json
from pathlib import Path
import unittest
from itertools import product,permutations
from main import vote

C=json.loads(Path("config.json").read_text())
T,K=C["labels"]
V=[[k,T] for k in C["panel"]]


class Votes(unittest.TestCase):
    def test_all(self):
        for choices in product([T,K,"abstain",None],repeat=5):
            rows=[[a,l] for a,l in zip(C["panel"],choices) if l]
            r=vote(rows,C)
            t,k=choices.count(T),choices.count(K)
            self.assertEqual(r["state"]=="suggest",(max(t,k),min(t,k)) in [(4,0),(3,1),(5,0),(4,1)])
            if r["state"]=="suggest":
                self.assertEqual(r["label"],T if t>k else K)

    def test_order(self):
        rows=V[:4]+[["e",K]]
        for order in permutations(rows):
            self.assertEqual(vote(list(order),C),{"state":"suggest","label":T,"gap":3})

    def test_duplicate(self):
        self.assertEqual(vote(V[:4]+[V[0]],C)["state"],"review")

    def test_foreign(self):
        self.assertEqual(vote(V[:4]+[["x",T]],C)["state"],"review")

    def test_unknown(self):
        self.assertEqual(vote(V[:4]+[["e","refund"]],C)["state"],"review")

    def test_bad_shape(self):
        for v in [None,V+V,[{}],[[]]]:
            self.assertEqual(vote(v,C)["state"],"review")

    def test_shared_error(self):
        actual=K
        self.assertNotEqual(vote(V,C)["label"],actual)
