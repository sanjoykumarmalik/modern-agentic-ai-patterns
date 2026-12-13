import unittest,itertools,json
from pathlib import Path
from main import readable,simulate,sweep,CFG
class Tests(unittest.TestCase):
    def test_matrix(self):
        for t,a,r,v,b,c in itertools.product([0,99,100,101],[True,False],[True,False],[7,8],[[],["cache"]],[[],["index"]]):
            x=simulate([t,a,r,v,[b,c]])
            self.assertEqual(x["hit"],t in (0,99) and a and not r and v==7)
            if r or t>=100:
                self.assertEqual(x["remaining"],{} if v==7 else {"cache":8})
    def test_permission(self):
        self.assertEqual(simulate([91,False,False,7,[[]]])["state"],"active")
    def test_outage(self):
        self.assertEqual(simulate([100,True,False,7,[["index"]]])["pending"],["index"])
    def test_budget(self):
        self.assertEqual(simulate([90,True,True,7,[["summary"]]*2])["state"],"escalate")
    def test_absent(self):
        row=dict(version=7,pending={"cache"},tries={"cache":0})
        sweep(row,{},[],CFG);sweep(row,{},[],CFG)
        self.assertEqual(row["tries"]["cache"],1)
    def test_unknown(self):
        for i in range(6):
            args=[99,100,True,False,7,7];args[i]=None
            self.assertFalse(readable(*args))
    def test_bad_input(self):
        for row in [[-1,True,False,7,[]],[0,1,False,7,[]],[0,True,False,7,[["bad"]]]]:
            with self.assertRaises(ValueError):simulate(row)
    def test_clock_rollback(self):
        self.assertFalse(readable(90,100,True,True,7,7))
    def test_delayed(self):
        x=simulate([100,True,False,7,[]])
        self.assertFalse(x["hit"]);self.assertEqual(len(x["remaining"]),3)
