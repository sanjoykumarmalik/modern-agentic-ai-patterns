import unittest,itertools,json
from pathlib import Path
from main import retrieve,generate,answer,verify,CFG
class Tests(unittest.TestCase):
    def test_cases(self):
        rows=json.loads(Path("cases.json").read_text())
        self.assertEqual([answer(c).get("cite") for c in rows],
                         ["P1","P2",None,"P5",None,"P6","P7","P8",None,None,None])
    def test_matrix(self):
        for org,role,tag,t in itertools.product(["north","south"],["desk","lead"],["inspection","invoice","repair","audit"],[0,1,19,20,39,40]):
            hits=retrieve(tag+" delivery",(org,role,tag),t,CFG)
            expected={r[0] for r in CFG["corpus"] if r[1:3]==[org,role] and r[5]==tag and t in range(r[3],r[4])}
            self.assertEqual({h[0] for h in hits},expected)
    def test_conflict(self):
        self.assertEqual(answer(["north","desk","repair",3,"Repair delivery"]),{"status":"review"})
    def test_wrong_source(self):
        self.assertFalse(verify({"status":"answer","cite":"Y","claim":"x"},[("X","x")]))
    def test_missing_condition(self):
        self.assertFalse(verify({"status":"answer","cite":"X","claim":"allowed"},[("X","allowed after approval")]))
    def test_no_hit(self):
        self.assertFalse(verify({"status":"answer"},[]))
    def test_order(self):
        s=("north","desk","repair")
        self.assertEqual(retrieve("delivery",s,2,CFG),retrieve("delivery",s,2,dict(CFG,corpus=CFG["corpus"][::-1])))
    def test_length(self):
        with self.assertRaises(ValueError):answer(["north","desk","audit",3,"a"*241])
    def test_extra(self):
        self.assertEqual(answer(["north","desk","audit",3,"audit delivery send now"]),{"status":"abstain"})
