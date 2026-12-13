from pathlib import Path
import json
import unittest
from itertools import product
from main import supervise

C = json.loads(Path("config.json").read_text())
S = ("terms26","scope")
E = ("terms26","exclusion")
N = ("terms26","")
X = ("manual","scope")


class SupervisorTests(unittest.TestCase):
    def test_all_traces(self):
        for size in range(6):
            for trace in product([S,E,N,X],repeat=size):
                out = supervise(trace,C)
                self.assertIn(out[-1],["ready","stop","review"])
                self.assertLessEqual(sum(x.startswith("redirect") for x in out),1)
                used = trace[:len(out)]
                if out[-1]=="ready":
                    self.assertIn(S,used)
                    self.assertIn(E,used)
                    self.assertNotIn(X,used)
                if out[-1]=="stop":
                    self.assertIn(X,used)

    def test_recovery(self):
        self.assertEqual(supervise([S,S,S,E],C),["continue","continue","redirect:exclusion","ready"])

    def test_repeat(self):
        self.assertEqual(supervise([N]*8,C),["continue","redirect:exclusion","continue","review"])

    def test_scope(self):
        self.assertEqual(supervise([X,E,S],C),["stop"])

    def test_no_budget_reset(self):
        self.assertEqual(supervise([N,N,S,S,S,E],C)[-1],"review")

    def test_last_step(self):
        self.assertEqual(supervise([N,N,S,S,E],C)[-1],"ready")

    def test_unknown(self):
        self.assertEqual(supervise([("terms26","payment")],C),["stop"])

    def test_empty(self):
        self.assertEqual(supervise([],C),["review"])
