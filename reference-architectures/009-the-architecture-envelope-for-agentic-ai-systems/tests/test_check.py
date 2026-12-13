from src.check import rows, evaluate
import unittest


class Evidence(unittest.TestCase):
    def setUp(self):
        self.r=rows()
        self.r[-1].update(calls="4", reserved="5000")

    def test_baseline(self):
        self.assertEqual(evaluate(rows()),("FAIL",["R20: calls=5","R20: reserved=6000"]))

    def test_threshold(self):
        self.assertEqual(evaluate(self.r)[0],"PASS")

    def test_latency(self):
        self.r[-2]["ack_ms"]="2001"
        self.assertEqual(evaluate(self.r)[1],["ack p95=2001"])

    def test_gap(self):
        self.r[0]["reserved"]=""
        self.assertEqual(evaluate(self.r)[0],"UNKNOWN")

    def test_failure_and_gap(self):
        self.r[0]["calls"]="5"
        self.r[1]["duplicate"]=""
        result,issues=evaluate(self.r)
        self.assertEqual((result,len(issues)),("FAIL",2))

    def test_unauthorized(self):
        for name in ("duplicate","cross_tenant","changed_slot"):
            r=rows()
            r[-1]=dict(self.r[-1])
            r[0][name]="1"
            self.assertEqual(evaluate(r)[0],"FAIL")

    def test_empty(self):
        self.assertEqual(evaluate([])[0],"UNKNOWN")

    def test_duplicate_id(self):
        self.r[1]["run"]="R01"
        self.assertEqual(evaluate(self.r)[0],"UNKNOWN")
