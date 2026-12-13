import unittest
import json
from pathlib import Path
from itertools import product
from main import Desk,run

C=json.loads(Path("config.json").read_text())


class JobTests(unittest.TestCase):
    def test_traces(self):
        for ops in product(["work","fail","cancel","submit","poll"],repeat=4):
            d=Desk(C)
            d.submit("J1","I42")
            for op in ops:
                before=d.poll("J1","north")
                if op=="submit":d.submit("J1","I42")
                elif op=="cancel":d.cancel("J1")
                elif op=="poll":d.poll("J1","north")
                else:d.work(op=="fail")
                state=d.poll("J1","north")
                if before!="queued":self.assertEqual(before,state)
                self.assertEqual(len(d.q),int(state=="queued"))
                self.assertLessEqual(d.jobs["J1"]["attempts"],2)

    def test_receipt(self):
        self.assertEqual(run(["submit","poll","work","poll"],C),["J1","queued","done","done"])

    def test_failed(self):
        self.assertEqual(run(["submit","fail","fail","work"],C)[-2:],["failed","idle"])

    def test_tenant(self):
        d=Desk(C)
        d.submit("x","A")
        self.assertEqual(d.poll("x","south"),"unavailable")

    def test_conflict(self):
        d=Desk(C)
        d.submit("x","A")
        with self.assertRaises(ValueError):d.submit("x","B")

    def test_capacity(self):
        d=Desk(C)
        d.submit("x","A")
        d.submit("y","B")
        with self.assertRaises(OverflowError):d.submit("z","C")
        self.assertNotIn("z",d.jobs)

    def test_fair(self):
        d=Desk(C)
        d.submit("x","A")
        d.submit("y","B")
        d.work(True)
        d.work()
        self.assertEqual(d.jobs["y"]["result"],"packet-B")
