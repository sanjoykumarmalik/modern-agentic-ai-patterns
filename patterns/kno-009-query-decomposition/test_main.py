import itertools
import unittest
import json
from pathlib import Path
from main import run, split


class TestPlan(unittest.TestCase):
    def setUp(self):
        self.cfg = json.loads(Path("config.json").read_text())

    def test_orders_outages(self):
        keys = ["procedure", "cause", "closure"]
        for order in itertools.permutations(keys):
            for mask in itertools.product([True, False], repeat=3):
                down = [k for k, failed in zip(keys, mask) if failed]
                r = run(" and ".join(order), down, self.cfg)
                self.assertEqual(list(r["slots"]), list(order))
                self.assertEqual(r["state"], "review" if down else "covered")
                self.assertEqual(r["reads"], 3)
                for k in keys:
                    self.assertEqual(r["slots"][k], None if k in down else self.cfg["records"][k][0])

    def test_alias(self):
        self.assertEqual(split(" Why, cause and SIGN-OFF ", 2), ["cause", "closure"])

    def test_invalid(self):
        for q in ["", None, "cause or closure", "cause,", "cause and south", "x"*161]:
            self.assertEqual(run(q, [], self.cfg), {"state":"clarify","reads":0})

    def test_limit(self):
        self.cfg["max_reads"] = 1
        self.assertEqual(run("cause and closure", [], self.cfg)["reads"], 0)

    def test_ambiguous(self):
        self.cfg["records"]["cause"].append("D9")
        self.assertIsNone(run("cause", [], self.cfg)["slots"]["cause"])

    def test_missing(self):
        del self.cfg["records"]["closure"]
        self.assertEqual(run("closure", [], self.cfg)["state"], "review")

    def test_scope(self):
        self.assertEqual(run("procedure", [], self.cfg)["scope"], "north/I42/E17")
