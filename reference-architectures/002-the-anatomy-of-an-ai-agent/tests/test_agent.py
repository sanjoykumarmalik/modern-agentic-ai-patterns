from dataclasses import asdict
import unittest
from src.agent import run, cases, propose


class Anatomy(unittest.TestCase):
    def setUp(self):
        self.c = cases()

    def test_route(self):
        r = run(self.c["routed"])
        self.assertEqual((r["receipt"], r["reads"]), ("B3", 1))

    def test_stale_hint(self):
        r = run(self.c["stale"])
        self.assertEqual([e["verdict"] for e in r["events"]], ["missing", "matched"])

    def test_memory_not_proof(self):
        self.assertEqual(run(self.c["absent"])["status"], "REVIEW")

    def test_no_scope_leak(self):
        seen = []
        def spy(v):
            seen.append(asdict(v))
            return propose(v)
        run(self.c["routed"], spy)
        self.assertEqual(seen, [dict(goal="locate_receipt",instruction="route-v1",
                                    hint="current",tried=(),remaining=2)])

    def test_unauthorized_key(self):
        for p in (None, {"action":"write"}, {"action":"read","source":"current","tenant":"T8"},
                  {"action":"read","source":"external"}, {"action":"stop"}):
            r = run(self.c["routed"], lambda v:p)
            self.assertEqual((r["reads"],r["status"]), (0,"REVIEW"))

    def test_scope_and_receipt(self):
        for k in ("tenant","slot","intent","receipt","state"):
            c = cases()["routed"]
            c["ledger"]["current"][k] = ""
            self.assertEqual(run(c)["status"], "REVIEW")

    def test_repeat(self):
        r = run(self.c["stale"], lambda v:dict(action="read",source="legacy"))
        self.assertEqual((r["reads"],r["reason"]), (1,"read_denied"))

    def test_revoked(self):
        r = run(self.c["stale"],permission=lambda s:s!="current")
        self.assertEqual((r["reads"],r["reason"]), (1,"read_denied"))

    def test_budget(self):
        self.assertEqual(run(self.c["stale"],limit=1)["reason"],"budget_spent")

    def test_language_independent(self):
        c = self.c["routed"]
        a = run(c)
        c["profile"]["language"] = "en"
        b = run(c)
        self.assertNotEqual(a.pop("language"), b.pop("language"))
        self.assertEqual(a,b)

    def test_no_raw_receipt_in_events(self):
        r = run(self.c["routed"])
        self.assertNotIn("B3", str(r["events"]))

    def test_wrong_tenant(self):
        self.assertEqual(run(self.c["mismatch"])["reason"], "scope_mismatch")
