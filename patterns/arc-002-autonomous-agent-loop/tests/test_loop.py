import unittest
from src.loop import run,cases,fixed


class Loop(unittest.TestCase):
    def setUp(self):
        self.a,self.b,self.c,self.d=cases()

    def test_match(self):
        self.assertEqual(run(self.a)["reason"],"dependency_lead")
        self.assertEqual(run(self.b)["reason"],"change_lead")

    def test_three(self):
        self.assertEqual(run(self.a,steps=3)["reason"],"dependency_lead")
        self.assertEqual(run(self.a,fixed,steps=3)["reason"],"steps")

    def test_cycle(self):
        self.assertEqual(run(self.d)["reason"],"cycle")

    def test_progress(self):
        q=iter(["logs","changes"])
        self.assertEqual(run({"results":{}},lambda _:{"read":next(q)})["reason"],"no_progress")

    def test_limits(self):
        for kw in (dict(tokens=299),dict(cents=2)):
            self.assertEqual(run(self.a,**kw)["reason"],"inference_budget")

    def test_late(self):
        self.assertEqual(run(self.a,deadline=540)["reason"],"deadline")
        self.assertEqual(run(self.a,deadline=541)["reason"],"dependency_lead")

    def test_denied(self):
        self.assertEqual(run(self.a,lambda _:{"read":"restart"})["reason"],"denied")

    def test_bad(self):
        self.a["results"]["metrics"]="other"
        self.assertEqual(run(self.a)["reason"],"invalid")

    def test_stop(self):
        self.assertEqual(run(self.a,lambda _:{"stop":True})["reason"],"review")

    def test_cancel(self):
        self.assertEqual(run(self.a,cancel=lambda:True)["decisions"],0)
