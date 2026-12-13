import itertools
from pathlib import Path
import unittest
import json
from main import plan, collect, run, worker, ROLES

C = json.loads(Path("config.json").read_text())
J = plan(list(ROLES),C)
R = [worker(k,v,[]) for k,v in J.items()]


class TestDesk(unittest.TestCase):
    def test_orders_and_subsets(self):
        for n in range(1,4):
            for keys in itertools.permutations(ROLES,n):
                jobs = plan(list(keys),C)
                for order in itertools.permutations(keys):
                    result = collect(jobs,[worker(k,jobs[k],[]) for k in order])
                    self.assertEqual(list(result["evidence"]),list(keys))
                    self.assertEqual(result["evidence"],{k:C["sources"][k] for k in keys})

    def test_injection(self):
        for i in range(4):
            item = list(R[0])
            item[i] = "other"
            self.assertEqual(collect(J,[item,*R[1:]]),{"state":"hold"})

    def test_missing(self):
        self.assertEqual(collect(J,R[:-1]),{"state":"hold"})

    def test_duplicate(self):
        self.assertEqual(collect(J,R+R),{"state":"hold"})

    def test_down(self):
        for k in ROLES:
            self.assertEqual(run(list(ROLES),[k],C),{"state":"hold"})

    def test_budget(self):
        self.assertFalse(plan(list(ROLES),dict(C,limit=2)))

    def test_reject(self):
        for req in [[],["refund"],[{}],None,["coverage"]*13]:
            self.assertEqual(run(req,[],C),{"state":"clarify"})

    def test_dedup(self):
        self.assertEqual(len(plan(["coverage"]*3,C)),1)
