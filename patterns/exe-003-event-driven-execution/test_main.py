import json
import unittest
from pathlib import Path
from itertools import product
from main import consume

C=json.loads(Path("config.json").read_text())
R=["e1","I42",2,"ready"]
F=["e2","I42",2,"failed"]
S=["e1","I42",1,"ready"]
X=["e1","I41",2,"ready"]


class Events(unittest.TestCase):
    def test_all(self):
        for seq in product([R,F,S,X],repeat=4):
            first=next((x for x in seq if x in [R,F]),None)
            r=consume(seq,C)
            self.assertEqual(r["intents"],int(first==R))
            self.assertEqual(r["log"].count("accepted"),int(first is not None))

    def test_duplicate(self):
        self.assertEqual(consume([R,R],C)["log"],["accepted","duplicate"])

    def test_collision(self):
        self.assertEqual(consume([R,[*R[:3],"failed"]],C)["log"][-1],"conflict")

    def test_foreign(self):
        self.assertEqual(consume([X,S,R],C)["log"],["foreign","foreign","accepted"])

    def test_late(self):
        self.assertEqual(consume([F,R],C)["state"],"review")

    def test_limit(self):
        self.assertEqual(consume([X]*8+[R],C)["state"],"waiting")

    def test_invalid(self):
        self.assertEqual(consume([[],None,["x","I42",True,"ready"]],C)["log"],["invalid"]*3)
