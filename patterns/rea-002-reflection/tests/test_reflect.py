from src.reflect import cases,learn,apply,actor
import unittest


class Reflection(unittest.TestCase):
    def setUp(self):
        self.data=cases()
        self.lesson=learn(self.data[0],0)

    def test_transfer(self):
        self.assertEqual(apply(self.data[1],self.lesson,1),16)

    def test_expiry(self):
        self.assertEqual(apply(self.data[1],self.lesson,10),32)

    def test_isolation(self):
        self.assertEqual(apply(self.data[3],self.lesson,1),16)
        self.assertEqual(apply(self.data[4],self.lesson,1),16)

    def test_no_lesson(self):
        self.assertIsNone(learn(self.data[2],0))
        self.assertIsNone(learn(self.data[5],0))

    def test_extra(self):
        self.assertIsNone(learn(self.data[0],0,lambda _:{"rule":"exclude_subtotals","answer":10}))

    def test_no_leak(self):
        c=self.data[1]
        c["expected"]=888
        self.assertEqual(apply(c,self.lesson,1),16)

    def test_wrong_even_with_lesson(self):
        self.assertNotEqual(apply(self.data[5],self.lesson,1),9)

    def test_deterministic_baseline(self):
        c=self.data[1]
        self.assertEqual(actor(c["rows"],"exclude_subtotals"),apply(c,self.lesson,1))
