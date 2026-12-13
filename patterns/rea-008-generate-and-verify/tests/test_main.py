from src.main import *
import unittest
from copy import deepcopy
r=dict(revision="r7",currency="INR",lines=[["A",2,1500],["B",1,2000]],total=5000)
cfg=dict(currency="INR",max_lines=100)
def v(**patch):
    return verify({**r,**patch},r,cfg)
class Invoice(unittest.TestCase):
    def test_order(self):
        self.assertEqual(v()[0],"verified")
        self.assertEqual(v(),v(lines=r["lines"][::-1]))
    def test_offset(self):
        self.assertEqual(v(lines=[["A",2,1600],["B",1,1800]])[1],"line_mismatch")
    def test_duplicate(self):
        self.assertEqual(v(lines=[["A",2,1500],["A",1,2000]])[1],"line_id")
    def test_unknown(self):
        for x in [None,{},dict(r,total=0),dict(r,currency="USD")]:
            self.assertEqual(verify(r,x,cfg),("unknown","source",None))
    def test_currency(self):
        self.assertEqual(v(currency="USD")[1],"currency")
    def test_arithmetic(self):
        self.assertEqual(v(total=5001)[1],"arithmetic")
    def test_type(self):
        for x in [True,1.0,0,-1,"2",1000001]:
            self.assertEqual(v(lines=[["A",x,1]])[1],"quantity_or_price")
    def test_stale(self):
        self.assertEqual(v(revision="r5"),("unknown","revision",None))
    def test_extra(self):
        self.assertEqual(v(approved=True)[1],"fields")
    def test_size(self):
        self.assertEqual(v(lines=[])[1],"rows")
        with self.assertRaises(ValueError):verify(r,r,dict(cfg,max_lines=False))
    def test_mutation(self):
        changed=deepcopy(r)
        changed["lines"][0][1]=1
        changed["total"]=3500
        self.assertNotEqual(verify(changed,changed,cfg)[2],v()[2])
