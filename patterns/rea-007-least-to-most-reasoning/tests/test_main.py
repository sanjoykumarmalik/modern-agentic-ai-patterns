from src.main import *
import unittest
f=dict(kind="custom",age=9,sealed=True)
def trial(*args, cap=3):
    seq=iter(args)
    return solve(f, lambda s,c:next(seq), cap)
class Cases(unittest.TestCase):
    def test_good(self):
        self.assertEqual(trial("custom",False,"specialist")[0],"proposed")
    def test_first_error(self):
        self.assertEqual(trial("standard"),("mismatch",{},["item"]))
    def test_type(self):
        self.assertEqual(trial("custom",0)[0],"mismatch")
    def test_unknown(self):
        self.assertEqual(trial("custom",None)[0],"unknown")
    def test_cap(self):
        self.assertEqual(trial("custom",cap=1)[0],"budget")
        with self.assertRaises(ValueError):trial(cap=True)
    def test_context(self):
        log=[]
        def ask(s,c):
            log.append(c)
            return ["custom",False,"specialist"][len(log)-1]
        solve(f,ask,3)
        self.assertEqual(log,[{"kind":"custom"},{"item":"custom","age":9},
                              {"window":False,"sealed":True}])
    def test_final_error(self):
        self.assertEqual(trial("custom",False,"desk")[0],"mismatch")
    def test_bad_input(self):
        for patch in ({"age":-1},{"age":True},{"sealed":1},{"kind":"other"}):
            with self.assertRaises(ValueError):facts({**f,**patch})
    def test_boundaries(self):
        for kind,d in [("custom",7),("standard",30)]:
            for age in [d-1,d,d+1]:
                for sealed in [True,False]:
                    row=dict(kind=kind,age=age,sealed=sealed)
                    seq=iter([kind,age<=d,rule(row)])
                    status,a,_=solve(row,lambda s,c:next(seq),3)
                    self.assertEqual(status,"proposed")
                    self.assertEqual(a["route"],rule(row))
