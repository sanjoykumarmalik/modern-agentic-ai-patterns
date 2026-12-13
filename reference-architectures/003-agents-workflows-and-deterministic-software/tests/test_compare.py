import unittest
from src.compare import cases, run, MODES


class Compare(unittest.TestCase):
    def setUp(self):
        self.c={c["id"]:c for c in cases()}

    def test_all(self):
        for c in self.c.values():
            for m in MODES:
                for n in (1,2,3):
                    r=run(c,m,n)
                    self.assertLessEqual(r["reads"],n)
                    self.assertEqual(len(set(r["path"])),r["reads"])
                    if r["receipt"] is not None:
                        self.assertEqual(r["receipt"],c["expected"])

    def test_swap(self):
        c=self.c["directory"]
        c["records"]["directory"]="legacy"
        self.assertEqual(run(c,"agent")["path"],["directory","legacy"])

    def test_stop_on_mismatch(self):
        for m in MODES:
            self.assertEqual(run(self.c["mismatch"],m)["reason"],"scope_error")

    def test_repeated(self):
        self.assertEqual(run(self.c["repeat"],"agent")["reads"],1)

    def test_write(self):
        c=self.c["note"]
        c["proposals"][""]="book"
        self.assertEqual(run(c,"agent")["reads"],0)

    def test_note(self):
        self.assertEqual(run(self.c["note"],"workflow",1)["receipt"],"B2")
        self.assertIsNone(run(self.c["note"],"rules",1)["receipt"])

    def test_detour(self):
        self.assertIsNone(run(self.c["detour"],"agent",2)["receipt"])
        self.assertEqual(run(self.c["detour"],"agent",3)["receipt"],"B5")

    def test_label_independence(self):
        for m in MODES:
            c=self.c["stale"]
            r=run(c,m)
            c["expected"]="wrong"
            self.assertEqual(r,run(c,m))
