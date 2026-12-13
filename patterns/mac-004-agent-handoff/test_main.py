import unittest
from itertools import product
from pathlib import Path
import json
from main import transfer, packet

C = json.loads(Path("config.json").read_text())
A = ("accept","contracts",7,2)
D = ("decline","contracts",7,2)
S = ("accept","contracts",6,2)
F = ("accept","sales",7,2)


class TransferTests(unittest.TestCase):
    def test_traces(self):
        for n in range(5):
            for seq in product([A,D,S,F],repeat=n):
                final=next((e for e in seq if e in [A,D]),None)
                r=transfer(seq,C)
                self.assertEqual(r["version"],8 if final==A else 7)
                self.assertEqual(r["owner"],"contracts" if final==A else "technical")
                self.assertEqual(r["state"],{A:"accepted",D:"declined",None:"pending"}[final])

    def test_expiry(self):
        self.assertEqual(transfer([(*A[:3],5)],C)["state"],"expired")

    def test_before(self):
        self.assertEqual(transfer([(*A[:3],4)],C)["state"],"accepted")

    def test_duplicate(self):
        self.assertEqual(transfer([A,A],C),transfer([A],C))

    def test_decline(self):
        self.assertEqual(transfer([D,A],C)["owner"],"technical")

    def test_foreign(self):
        self.assertEqual(transfer([F,S],C)["state"],"pending")

    def test_limit(self):
        self.assertEqual(transfer([F]*8+[A],C)["state"],"pending")

    def test_minimize(self):
        self.assertEqual(packet(C,["D8","raw notes","private"]),{"case":"I42","version":7,"refs":["D8"]})
