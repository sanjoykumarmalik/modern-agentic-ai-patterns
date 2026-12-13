import unittest
from src.lifecycle import replay, apply, fixtures


class Lifecycle(unittest.TestCase):
    def test_ownership(self):
        for events in fixtures().values():
            for s in replay(events):
                if s.effect=="unknown":
                    self.assertIn(s.owner,("runtime","operations"))

    def test_no_unauthorized_dispatch(self):
        for seq in (["admit"],["admit","propose"],fixtures()["denied"],fixtures()["cancel_before"]):
            with self.assertRaises(ValueError):
                replay(seq+["dispatch"])

    def test_no_second_write(self):
        with self.assertRaises(ValueError):
            replay(fixtures()["pending"]+["dispatch"])

    def test_late(self):
        final=replay(fixtures()["late"])[-1]
        self.assertEqual((final.run,final.effect,final.session),("handed_off","confirmed","closed"))

    def test_cancel(self):
        self.assertEqual(replay(fixtures()["cancel_before"])[-1].effect,"unsubmitted")
        s=replay(fixtures()["cancel_after"])[-1]
        self.assertEqual((s.run,s.effect),("cancelled","confirmed"))

    def test_conflict(self):
        s=replay(fixtures()["straight"])[-1]
        self.assertEqual(apply(s,"receipt:I42:B3"),s)
        for event in ("receipt:I42:B4","receipt:I41:B3","receipt:I42:"):
            with self.assertRaises(ValueError):
                apply(s,event)

    def test_close_only(self):
        s=replay(["admit","close"])[-1]
        self.assertEqual((s.session,s.run),("closed","active"))
