from src.main import *
import unittest
ev={k:{"field":k,"text":k} for k in FIELDS}
a={"impact":"impact"}
b=dict(a,owner="owner")
c=dict(b,next_update="next_update")
def play(*replies, rounds=2):
    return run(dict(evidence=ev,replies=replies),dict(rounds=rounds))

class Refinement(unittest.TestCase):
    def test_complete(self):
        self.assertEqual(play(c)["trace"],["draft"])
    def test_progress(self):
        self.assertEqual(play(a,["owner"],b,["next_update"],c)["status"],"ready")
    def test_stall(self):
        self.assertEqual(play(a,["owner"],a)["status"],"stalled")
    def test_regression(self):
        r=play(a,["owner"],{"owner":"owner"})
        self.assertEqual((r["status"],r["refs"],r["proposal"]),("regression",a,None))
    def test_wrong_field(self):
        self.assertEqual(play({"impact":"owner"})["status"],"bad_draft")
    def test_feedback(self):
        for v in (None,["impact"],["owner","owner"],[],[{}]):
            self.assertEqual(play(a,v)["status"],"bad_feedback")
    def test_scope(self):
        self.assertEqual(play(a,["owner"],c)["status"],"scope")
    def test_timeout(self):
        self.assertEqual(play(a,["owner"])["status"],"unsupported")
    def test_limit(self):
        self.assertEqual(play(a,rounds=0)["trace"],["draft"])
        with self.assertRaises(ValueError): play(a,rounds=True)
    def test_missing_evidence(self):
        self.assertEqual(play(a,["owner"],dict(a,owner="z"))["status"],"unsupported")
