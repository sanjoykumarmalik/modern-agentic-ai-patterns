import json
import unittest
from pathlib import Path
from itertools import product
from main import replay,EDGES

C=json.loads(Path("config.json").read_text())
OK=["close","approve","release"]


class WorkflowTests(unittest.TestCase):
    def test_sequences(self):
        for seq in product(["ballot","close","approve","release","cancel","reject"],repeat=5):
            r=replay(seq,C)
            accepted=[x for i,x in enumerate(seq) if i not in r["rejected"] and x!="ballot"]
            self.assertEqual(r["intents"],int(accepted==OK))
            self.assertEqual(r["state"]=="released",accepted==OK)
            self.assertLessEqual(r["intents"],1)

    def test_late(self):
        self.assertEqual(replay(["close","ballot"],C)["rejected"],[1])

    def test_duplicate(self):
        self.assertEqual(replay(OK+OK,C)["rejected"],[3,4,5])

    def test_cancel(self):
        for i in range(3):
            self.assertEqual(replay(OK[:i]+["cancel"]+OK[i:],C)["state"],"cancelled")

    def test_unknown(self):
        self.assertEqual(replay([{},"override"],C)["rejected"],[0,1])

    def test_bound(self):
        r=replay(["ballot"]*8+OK,C)
        self.assertEqual((r["remaining"],r["state"]),(3,"collecting"))

    def test_terminal(self):
        self.assertTrue(set(EDGES).isdisjoint(C["terminal"]))

    def test_reject(self):
        self.assertEqual(replay(["close","reject","release"],C)["state"],"cancelled")
