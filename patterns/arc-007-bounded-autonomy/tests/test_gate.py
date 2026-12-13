from src.gate import Gate,Ticket,digest,sample,replace
import unittest


class Policy(unittest.TestCase):
    def setUp(self):
        self.g=Gate()
        self.d=sample()
        self.t=Ticket(digest(self.d),"reviewer",10)

    def test_draft(self):
        self.assertEqual(self.g.decide(self.d,"draft"),"draft_only")
        self.assertFalse(self.g.accepted)

    def test_no_ticket(self):
        self.assertEqual(self.g.decide(self.d,"dispatch"),"approval_required")

    def test_changed(self):
        for field in ("recipient","body","intent"):
            self.assertEqual(self.g.decide(replace(self.d,**{field:"new"}),"dispatch",self.t),"changed")

    def test_scope(self):
        for field in ("tenant","actor","case"):
            self.assertEqual(self.g.decide(replace(self.d,**{field:"new"}),"dispatch",self.t),"denied")

    def test_expired(self):
        self.assertEqual(self.g.decide(self.d,"dispatch",self.t,10),"expired")

    def test_self_approval(self):
        self.g.reviewers.add("operator")
        self.assertEqual(self.g.decide(self.d,"dispatch",replace(self.t,reviewer="operator")),"reviewer_denied")

    def test_revoke(self):
        self.g.permissions.remove("dispatch")
        self.assertEqual(self.g.decide(self.d,"dispatch",self.t),"denied")

    def test_stop(self):
        self.g.stopped=True
        self.assertEqual(self.g.decide(self.d,"dispatch",self.t),"stopped")

    def test_replay(self):
        self.assertEqual(self.g.decide(self.d,"dispatch",self.t),"simulated_dispatch")
        self.assertEqual(self.g.decide(self.d,"dispatch",self.t),"prior_result")
        self.assertEqual(self.g.decide(replace(self.d,body="new"),"dispatch",self.t),"conflict")
        self.assertEqual(len(self.g.accepted),1)

    def test_no_unknown(self):
        self.assertEqual(self.g.decide(self.d,"delete",self.t),"denied")
