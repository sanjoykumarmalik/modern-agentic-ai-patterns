import unittest
import json
from pathlib import Path
from itertools import product
from main import admit

C = json.loads(Path("config.json").read_text())


class TeamTests(unittest.TestCase):
    def test_budgets(self):
        for mask in product([False,True],repeat=4):
            req = {}
            for team,flags in zip(["technical","contracts"],[mask[:2],mask[2:]]):
                keys = [k for k,f in zip(C["teams"][team]["roles"],flags) if f]
                if keys:
                    req[team]=keys
            cost=sum(x*y for x,y in zip(mask,[1,2,1,1]))
            for budget in range(6):
                r=admit(req,dict(C,budget=budget))
                self.assertEqual(r["state"]=="reserved",0<cost<=budget)
                if r["state"]=="reserved":
                    self.assertEqual(r["units"],cost)

    def test_quota(self):
        cfg=json.loads(json.dumps(C))
        cfg["teams"]["technical"]["quota"]=1
        self.assertEqual(admit({"technical":["diagnose"]},cfg),{"state":"hold"})

    def test_no_cross_team(self):
        self.assertEqual(admit({"technical":["scope"]},C),{"state":"hold"})

    def test_invalid(self):
        for req in [None,[],{},{"technical":[]},{"contracts":[{}]},{"regional":["scope"]}]:
            self.assertEqual(admit(req,C),{"state":"hold"})

    def test_duplicate(self):
        self.assertEqual(admit({"technical":["inspect"]*2},C),{"state":"hold"})

    def test_atomic(self):
        self.assertEqual(admit({"technical":["scope"],"contracts":["scope"]},C),{"state":"hold"})

    def test_order(self):
        a={"technical":["inspect"],"contracts":["scope"]}
        self.assertEqual(admit(a,C),admit(dict(reversed(list(a.items()))),C))

    def test_cost(self):
        cfg=json.loads(json.dumps(C))
        cfg["teams"]["technical"]["roles"]["inspect"]=-1
        self.assertEqual(admit({"technical":["inspect"]},cfg),{"state":"hold"})
