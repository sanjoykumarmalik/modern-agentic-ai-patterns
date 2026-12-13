from src.restart import start, state, transition, acquire, cancel, choose, lookup
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path


class Restart(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.p=Path(tmp.name)/"job.db"
        start(self.p)
        self.a=acquire(self.p,0)

    def test_exclusive(self):
        with self.assertRaises(PermissionError):
            acquire(self.p,9)

    def test_expiry(self):
        with self.assertRaises(PermissionError):
            transition(self.p,self.a,10,"reserve")

    def test_stale_even_with_bad_clock(self):
        acquire(self.p,10)
        with self.assertRaises(PermissionError):
            transition(self.p,self.a,2,"reserve")

    def test_reservation_survives(self):
        transition(self.p,self.a,1,"reserve")
        b=acquire(self.p,10)
        transition(self.p,b,11,"recover")
        self.assertEqual(state(self.p),(2,20,1,"unknown"))

    def test_limit(self):
        for t in (1,3):
            transition(self.p,self.a,t,"reserve")
            transition(self.p,self.a,t+1,"recover")
        with self.assertRaises(ValueError):
            transition(self.p,self.a,5,"reserve")
        self.assertEqual(choose("unknown",0),"stop")

    def test_cancel(self):
        transition(self.p,self.a,1,"reserve")
        cancel(self.p)
        with self.assertRaises(PermissionError):
            transition(self.p,self.a,2,"complete")
        self.assertEqual(state(self.p)[3],"cancelled")

    def test_capability(self):
        with self.assertRaises(PermissionError):
            lookup(set())

    def test_terminal(self):
        transition(self.p,self.a,1,"reserve")
        transition(self.p,self.a,2,"complete")
        cancel(self.p)
        self.assertEqual(state(self.p)[3],"done")
        with self.assertRaises(PermissionError):
            acquire(self.p,20)
