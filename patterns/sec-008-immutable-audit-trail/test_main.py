from main import build,verify,load,replay
import unittest,copy

class Audit(unittest.TestCase):
    def setUp(self):
        self.e,self.c=load("cases"),load("config")
        self.rows,self.anchor=build(self.e,self.c)
    def test_variants(self):
        self.assertEqual(replay(self.e,self.c)["checks"],dict(original=True,truncated=False,swapped=False,rewritten=False,duplicated=False,empty=False))
    def test_each_field(self):
        for i in range(4):
            for j in range(4):
                rows=copy.deepcopy(self.rows)
                rows[i]["event"][j]+="x"
                self.assertFalse(verify(rows,self.anchor,self.c))
    def test_other_stream(self):
        self.assertFalse(verify(self.rows,self.anchor,dict(self.c,stream="desk-8")))
    def test_duplicate_id(self):
        with self.assertRaises(ValueError):build(self.e+self.e,self.c)
    def test_trust_limit(self):
        forged,other=build(self.e[:-1],self.c)
        self.assertTrue(verify(forged,other,self.c))
        self.assertFalse(verify(forged,self.anchor,self.c))
    def test_wrong_sequence(self):
        self.rows[0]["seq"]=True
        self.assertFalse(verify(self.rows,self.anchor,self.c))
