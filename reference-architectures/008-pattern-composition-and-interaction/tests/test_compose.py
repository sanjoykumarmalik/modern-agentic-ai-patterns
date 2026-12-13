import unittest
from concurrent.futures import ThreadPoolExecutor
from src.compose import Budget, investigate, Approval, allowed


class Composition(unittest.TestCase):
    def test_multiplication(self):
        self.assertEqual(len(investigate((3,2,3),Budget(100))[1]),18)

    def test_cap(self):
        self.assertEqual(len(investigate((3,2,3),Budget(4))[1]),4)

    def test_last_success(self):
        self.assertEqual(investigate((1,1,4),Budget(4),4)[0],"matched")

    def test_shared(self):
        budget=Budget(4)
        with ThreadPoolExecutor(max_workers=8) as pool:
            results=list(pool.map(lambda _: budget.reserve(), range(100)))
        self.assertEqual(sum(results),4)

    def test_zero(self):
        self.assertEqual(investigate((3,2,3),Budget(0)),("budget",[]))

    def test_expiry(self):
        ticket=Approval("I42","S9",10)
        self.assertTrue(allowed(ticket,"I42","S9",9))
        self.assertFalse(allowed(ticket,"I42","S9",10))

    def test_modified(self):
        ticket=Approval("I42","S9",10)
        self.assertFalse(allowed(ticket,"I42","S8",4))
        self.assertFalse(allowed(ticket,"I43","S9",4))
