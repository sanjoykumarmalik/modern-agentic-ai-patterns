import unittest
from src.agent import run, cases, fixed, replay


class Agent(unittest.TestCase):
    def test_outcomes(self):
        for c in cases():
            for controller in (fixed,replay):
                self.assertEqual(run(c,controller)["code"],c["expected"])

    def test_confounded_incident(self):
        self.assertEqual(run(cases()[2])["code"],"delivery_review")

    def test_limit(self):
        self.assertEqual(run(cases()[2],limit=2)["code"],"budget")

    def test_modified(self):
        r=run(cases()[0],lambda _:{"read":"subscription","case":"C2"})
        self.assertEqual(r["trace"],[])

    def test_repeat(self):
        self.assertEqual(run(cases()[1],lambda _:{"read":"incident"})["code"],"blocked")

    def test_scope(self):
        c=cases()[0]
        c["records"]["subscription"]["case"]="other"
        self.assertEqual(run(c)["code"],"unverified")

    def test_denied(self):
        c=cases()[0]
        c["grants"]=[]
        self.assertEqual(run(c,lambda _:{"read":"subscription"})["code"],"blocked")

    def test_cancel(self):
        c=iter([False,True])
        self.assertEqual(run(cases()[0],cancelled=lambda:next(c))["trace"],[])

    def test_no_evidence(self):
        self.assertEqual(run(cases()[0],lambda _:{"stop":True})["code"],"review")
