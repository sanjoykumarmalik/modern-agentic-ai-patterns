import unittest
from src.lab import cases, run, POLICIES


class Lab(unittest.TestCase):
    def setUp(self):
        self.data = {c["id"]: c for c in cases()}

    def test_budget_and_correctness(self):
        for limit in (1, 2, 3):
            for p in POLICIES:
                for c in self.data.values():
                    r = run(c, p, limit)
                    self.assertLessEqual(r["reads"], limit)
                    if r["status"] == "CONFIRMED":
                        self.assertEqual(r["receipt"], c["expected"])

    def test_counterexample(self):
        c = self.data["stale"]
        self.assertEqual(run(c, "fixed")["receipt"], "B4")
        self.assertEqual(run(c, "routed")["status"], "REVIEW")

    def test_expanded_budget(self):
        self.assertEqual(run(self.data["no-hint"], "fixed", 3)["receipt"], "B5")

    def test_mismatch(self):
        for key in ("intent", "tenant", "slot", "receipt"):
            c = self.data["direct"]
            c["responses"]["index"][key] = ""
            self.assertEqual(run(c, "lookup")["status"], "REVIEW")

    def test_no_write_or_repeat(self):
        for proposal in ("book", "index"):
            r = run(self.data["old"], "routed", selector=lambda p,t: "index" if not t else proposal)
            self.assertEqual((r["reason"], r["reads"]), ("blocked_proposal", 1))

    def test_malformed(self):
        c = self.data["direct"]
        c["responses"]["index"] = "bad"
        self.assertEqual(run(c, "fixed")["reason"], "invalid_response")

    def test_bad_limit(self):
        with self.assertRaises(ValueError):
            run(self.data["new"], "fixed", 0)

    def test_no_label_leak(self):
        c = self.data["new"]
        c["expected"] = "invented"
        self.assertEqual(run(c,"routed")["receipt"], "B3")
