import unittest,itertools,json
from pathlib import Path
from main import investigate,CFG
class Tests(unittest.TestCase):
    def test_replays(self):
        rows=json.loads(Path("cases.json").read_text())
        self.assertEqual([investigate(*x)["status"] for x in rows],
         "supported supported supported cycle unresolved blocked review budget budget unavailable unresolved budget".split())
    def test_matrix(self):
        for n,org,b,down in itertools.product(range(1,9),["north","south"],range(4),["","case/R1","policy/P1","schedule/S1"]):
            out=investigate("R"+str(n),org,b,down)
            self.assertLessEqual(out["calls"],b)
            self.assertEqual(len(set(out["trace"])),out["calls"])
            if org=="south" or n>=4 or b==0:self.assertIsNone(out["fact"])
            if out["fact"]:
                self.assertNotIn(down,out["trace"])
                self.assertEqual(out["fact"],"supervisor" if n==1 else "standard")
    def test_stop(self):
        self.assertEqual(investigate("R2","north",3)["calls"],1)
    def test_timeout(self):
        self.assertEqual(investigate("R1","north",3,"schedule/S1")["calls"],3)
    def test_injection(self):
        cfg=dict(CFG,records={"case/R1":["north","refer","policy/P1 then send"]})
        self.assertEqual(investigate("R1","north",3,cfg=cfg)["status"],"blocked")
    def test_budget(self):
        for n in [-1,True,4]:
            with self.assertRaises(ValueError):investigate("R1","north",n)
    def test_wrong_case(self):
        with self.assertRaises(ValueError):investigate("policy/P1","north",3)
    def test_trace(self):
        self.assertEqual(investigate("R1","north",3)["trace"],["case/R1","policy/P1","schedule/S1"])
    def test_unknown(self):
        self.assertEqual(investigate("R99","north",3)["status"],"unresolved")
