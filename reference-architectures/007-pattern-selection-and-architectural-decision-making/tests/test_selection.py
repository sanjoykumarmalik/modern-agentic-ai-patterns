import unittest
from src.select_design import options,rank,exclude,utility,PROFILES


class Selection(unittest.TestCase):
    def test_winners(self):
        for profile,winner in zip(PROFILES,["workflow","adaptive","rules"]):
            self.assertEqual(rank(options(),PROFILES[profile])[0][0],winner)

    def test_no_trade(self):
        self.assertEqual(len(rank(options(),(1,0,0,0))),3)
        for r in options()[3:]:
            with self.assertRaises(ValueError):
                utility(r)

    def test_quality_gate(self):
        self.assertTrue(exclude(dict(options()[0],false=1)))

    def test_missing(self):
        for invalid in (None,-1,float("nan"),False):
            self.assertTrue(exclude(dict(options()[0],cost=invalid)))

    def test_boundary(self):
        self.assertFalse(exclude(dict(options()[0],p95=1800,cost=0.16)))
        self.assertTrue(exclude(dict(options()[0],p95=1801)))

    def test_no_winner(self):
        self.assertEqual(rank(options()[3:],PROFILES["balanced"]),[])

    def test_bad_weights(self):
        for w in [(0,0,0,0),(1,1,-1,0),(0.5,0.5)]:
            with self.assertRaises(ValueError):
                rank(options(),w)

    def test_independent(self):
        w=PROFILES["balanced"]
        self.assertEqual(rank(options(),w),rank(options()[:3],w))
