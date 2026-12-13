import unittest,itertools
from main import chain,CFG
class Tests(unittest.TestCase):
    def test_matrix(self):
        for day,org,cap,mask in itertools.product([0,9,10,19,20,24,25,30],["north","south"],range(4),range(8)):
            removed=[k for i,k in enumerate("ABC") if mask&(1<<i)]
            x=chain("D",org,day,removed,cap)
            self.assertLessEqual(len(x["proof"]),cap)
            expected=None
            if org=="north" and cap==3:
                if day<10 and mask==0:expected="U4"
                if 10<=day<20 and not mask&3:expected="U8"
                if 20<=day<25:expected="U6"
            self.assertEqual(x["result"],expected)
    def test_proof(self):
        self.assertEqual(chain("D","north",9,[],3)["proof"],["A","B","C"])
    def test_ambiguous(self):
        self.assertEqual(chain("D","north",25,[],3)["status"],"ambiguous")
    def test_wrong_relation(self):
        self.assertEqual(chain("D","north",9,["A"],3)["status"],"missing")
    def test_duplicate(self):
        self.assertEqual(chain("D","north",9,[],3,dict(CFG,edges=CFG["edges"]*2))["result"],"U4")
    def test_order(self):
        self.assertEqual(chain("D","north",9,[],3,dict(CFG,edges=CFG["edges"][::-1]))["proof"],["A","B","C"])
    def test_invalid(self):
        for val in [True,4,-1]:
            with self.assertRaises(ValueError):chain("D","north",9,[],val)
    def test_no_shortcut(self):
        self.assertIsNone(chain("D","north",9,["B"],3)["result"])
    def test_partial(self):
        self.assertEqual(chain("D","north",10,[],2),dict(result=None,status="budget",proof=["A","B"]))
