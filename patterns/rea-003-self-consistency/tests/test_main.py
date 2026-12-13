from src.main import *
import unittest
cfg={"slots":5,"gap":2}
class TestVote(unittest.TestCase):
    def v(self,*a):
        return vote(list(a),12,cfg)["proposal"]
    def test_merge(self):
        self.assertEqual(self.v("2 CS","24 EA","2 CS","1 CS",None),24)
    def test_tie(self):
        self.assertIsNone(self.v("1 CS","2 CS","12 EA","24 EA",None))
    def test_gap(self):
        self.assertIsNone(self.v(*(["2 CS"]*3+["1 CS"]*2)))
    def test_minority(self):
        self.assertIsNone(self.v("1 CS","12 EA",None,None,None))
    def test_invalid(self):
        self.assertIsNone(self.v("0 EA","-1 EA","2.5 CS",True,"99999 CS"))
    def test_short(self):
        with self.assertRaises(ValueError): self.v("1 CS")
    def test_pack(self):
        with self.assertRaises(ValueError): vote([None]*5,True,cfg)
    def test_correlated(self):
        self.assertFalse(run(dict(samples=["2 CS"]*4+["1 CS"],line="12 EA",gold=12,pack=12),cfg)["correct"])
    def test_rule(self):
        self.assertEqual(units("2 CS",12),24)
        self.assertIsNone(units("ship 2 CS",12))
