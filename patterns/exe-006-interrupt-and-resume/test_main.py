from itertools import product
import json
from pathlib import Path
import unittest
from main import resume

C=json.loads(Path("config.json").read_text())
A=["W9",3,"lead","approve",4]
B=["W8",2,"worker","reject",10]


class WaitTests(unittest.TestCase):
    def test_matrix(self):
        for event in product(*zip(A,B)):
            r=resume([list(event)],C)
            self.assertEqual(r["state"]=="resumed",list(event)==A)

    def test_repeat(self):
        self.assertEqual(resume([A,A],C)["log"],["consumed","closed"])

    def test_decline(self):
        self.assertEqual(resume([[*A[:3],"reject",3],A],C)["state"],"rejected")

    def test_stale(self):
        self.assertEqual(resume([A],dict(C,revision=4))["state"],"waiting")

    def test_expiry(self):
        self.assertEqual(resume([[*A[:4],10]],C)["state"],"expired")

    def test_invalid(self):
        for item in [None,[],[*A[:4],True],[*A[:3],"yes",3]]:
            self.assertEqual(resume([item],C)["log"],["invalid"])

    def test_empty(self):
        self.assertEqual(resume([],C)["state"],"waiting")

    def test_limit(self):
        self.assertEqual(resume([None]*6+[A],C)["state"],"waiting")
