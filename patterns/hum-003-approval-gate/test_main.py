from main import gate,run,digest
from itertools import product
from pathlib import Path
import json
import unittest

C=json.loads(Path("config.json").read_text())
P=C["proposal"]


class Approvals(unittest.TestCase):
    def test_matrix(self):
        for bits in product([0,1],repeat=5):
            patch={k:"other" for k,b in zip(P,bits) if b}
            for tick,actor,consent in product([9,10],["lead","worker"],[True,False]):
                ok=not any(bits) and tick==9 and actor=="lead" and consent
                self.assertEqual(run([patch,tick,actor,consent],C),
                                 ["authorized","duplicate"] if ok else ["hold","hold"])

    def test_order(self):
        self.assertEqual(digest(P),digest(dict(reversed(list(P.items())))))

    def test_extra(self):
        self.assertEqual(gate(dict(P,extra=True),1,"lead",True,C,set()),"hold")

    def test_boolean(self):
        self.assertEqual(gate(P,1,"lead",1,C,set()),"hold")

    def test_time(self):
        for t in [-1,True,10]:
            self.assertEqual(gate(P,t,"lead",True,C,set()),"hold")

    def test_revoke(self):
        self.assertEqual(gate(P,2,"lead",True,dict(C,reviewer="new"),set()),"hold")

    def test_no_burn(self):
        used=set()
        gate(P,1,"worker",True,C,used)
        self.assertFalse(used)
