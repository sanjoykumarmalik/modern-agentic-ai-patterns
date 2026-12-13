from pathlib import Path
from itertools import product
import json
import unittest
from main import project,receive

C = json.loads(Path("config.json").read_text())
GOOD = ["T9","technical",8,2,"D8","feed jam"]
BAD = ["T8","sales",7,5,"P2","approve"]


class DelegationTests(unittest.TestCase):
    def test_fields(self):
        for row in product(*zip(GOOD,BAD)):
            r=receive(list(row),C)
            self.assertEqual(r["state"]=="received",list(row)==GOOD)
            self.assertEqual(r["owner"],"contracts")

    def test_clock(self):
        for t in range(-1,8):
            a=GOOD.copy()
            a[3]=t
            self.assertEqual(receive(a,C)["state"]=="received",0<=t<5)

    def test_projection(self):
        self.assertEqual(project(C),{"task":"T9","record":"D8","expiry":5})

    def test_types(self):
        for i in [2,3]:
            a=GOOD.copy()
            a[i]=True
            self.assertEqual(receive(a,C)["state"],"review")

    def test_extra_action(self):
        self.assertEqual(receive(GOOD+["send"],C)["state"],"review")

    def test_malformed(self):
        for a in [None,[],{},GOOD[:-1]]:
            self.assertEqual(receive(a,C),{"owner":"contracts","state":"review"})

    def test_reassignment(self):
        self.assertEqual(receive(GOOD,dict(C,version=9,owner="reviewer")),
                         {"owner":"reviewer","state":"review"})
