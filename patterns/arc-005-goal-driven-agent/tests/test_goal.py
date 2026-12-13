import unittest
from src.goal import cases,run


class Goals(unittest.TestCase):
    def test_suite(self):
        self.assertEqual([run(c)["result"] for c in cases()],
                         ["ready","ready","reconcile","reconcile","review","review","review","cancelled"])

    def test_no_op(self):
        self.assertEqual(run(cases()[0],lambda v:self.fail())["trace"],[])

    def test_final_step(self):
        self.assertEqual(run(cases()[1],limit=1)["result"],"limit")
        self.assertEqual(run(cases()[1],limit=2)["result"],"ready")

    def test_changed_scope(self):
        c=cases()[0]
        c["state"]["destination"]="D5"
        self.assertEqual(run(c)["result"],"scope_changed")

    def test_out_of_order(self):
        self.assertEqual(run(cases()[1],lambda _:{"action":"reserve"})["result"],"denied")

    def test_no_retry(self):
        self.assertEqual(run(cases()[3])["trace"],["reserve"])

    def test_unapproved(self):
        self.assertEqual(run(cases()[5],lambda _:{"action":"reserve"})["result"],"denied")

    def test_unsupported_address(self):
        c=cases()[1]
        c["verified_address"]=False
        self.assertEqual(run(c)["trace"],["verify_address"])

    def test_no_false_claim(self):
        self.assertEqual(run(cases()[1],lambda _:{"action":"ready"})["result"],"denied")
