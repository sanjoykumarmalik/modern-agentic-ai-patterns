from src.main import *
import unittest
p={"a":["impact","Late"],"b":["cause","Queue"],"c":["recovery","Open"],
   "d":["recovery","Closed"],"e":["impact","Late"]}
def op(key,refs="",parents=""):
    return dict(id=key,refs=list(refs),parents=list(parents))
L=op("L","ab")
R=op("R","ac")
M=op("M","","LR")
class Graph(unittest.TestCase):
    def test_ready(self):
        self.assertEqual(compose(p,[L,R,M],3)["status"],"ready")
    def test_conflict(self):
        self.assertEqual(compose(p,[L,op("R","cd"),M],3)["conflicts"],["recovery"])
    def test_partial(self):
        self.assertEqual(compose(p,[L],1)["missing"],["recovery"])
    def test_duplicate(self):
        self.assertEqual(compose(p,[L,op("R","aae"),M],3)["groups"]["impact"]["Late"],["a","e"])
    def test_cycle(self):
        with self.assertRaises(ValueError): compose(p,[L,M,R],3)
    def test_unknown(self):
        with self.assertRaises(ValueError): compose(p,[op("X","z")],1)
    def test_disconnected(self):
        with self.assertRaises(ValueError): compose(p,[L,R],2)
    def test_reuse(self):
        ops=[L,R,M,op("S","e"),op("T","","LS"),op("U","","MT")]
        self.assertEqual(compose(p,ops,6)["nodes"]["U"],list("abce"))
    def test_cap(self):
        self.assertEqual(compose(p,[L,R,M],2)["status"],"budget")
    def test_bad_merge(self):
        for o in (op("M","c","LR"),op("M","","LL"),op("M","","L"),L):
            with self.assertRaises(ValueError): compose(p,[L,R,o],3)
    def test_packet(self):
        with self.assertRaises(ValueError): source({"a":["bad","text"]})

    def test_omitted(self):
        got=run(dict(packet=p,ops=[L,R,M]),dict(limit=3))
        self.assertEqual((got["status"],got["omitted"]),("review",["d","e"]))
