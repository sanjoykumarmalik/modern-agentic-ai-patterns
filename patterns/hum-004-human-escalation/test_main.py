import json
import unittest
from pathlib import Path
from itertools import product
from main import escalate

C=json.loads(Path("config.json").read_text())


class Escalation(unittest.TestCase):
    def test_combinations(self):
        for reason,refs,ack,tick in product(["dispute","identity","other"],[[],["C7"]],["","assets","contracts"],[0,14,15,16]):
            r=escalate(reason,refs,ack,tick,C)
            accepted=bool(refs and tick<15 and (reason,ack) in [("dispute","contracts"),("identity","assets")])
            self.assertEqual(r["state"]=="accepted",accepted)
            self.assertEqual(r["owner"],ack if accepted else "intake")

    def test_minimize(self):
        self.assertEqual(escalate("dispute",["private","C7","C7"],"",1,C)["refs"],["C7"])

    def test_pending(self):
        self.assertEqual(escalate("dispute",["C7"],"",2,C)["state"],"pending")

    def test_deadline(self):
        self.assertEqual(escalate("dispute",["C7"],"contracts",15,C)["notify"],"duty")

    def test_missing(self):
        self.assertEqual(escalate("dispute",["private"],"contracts",1,C)["state"],"manual")

    def test_time(self):
        with self.assertRaises(ValueError):escalate("identity",[],"",-1,C)
