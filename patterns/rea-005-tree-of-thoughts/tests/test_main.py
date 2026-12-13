from src.main import *
import unittest
class Tree(unittest.TestCase):
    def s(self,rows,width=2,budget=12):
        return search(rows,lambda p,i: rows[i],width,budget)
    def test_backups(self):
        self.assertEqual(self.s([[1,2],[1],[2,3]])[0],(2,1,3))
    def test_greedy(self):
        self.assertIsNone(self.s([[1,2],[1]],1)[0])
    def test_pruning(self):
        rows=[[1,2,3],[1],[2]]
        self.assertIsNone(self.s(rows)[0])
        self.assertEqual(self.s(rows,3)[0],(3,1,2))
    def test_budget(self):
        self.assertEqual(self.s([[1,2],[2]],2,2)[:3],(None,"budget",2))
    def test_dedup(self):
        self.assertEqual(self.s([[1,1],[2]])[2],2)
    def test_invalid(self):
        for x in (None,[True],[7],["1"],[1]*9):
            self.assertEqual(search([[1]],lambda p,i:x,1,1)[1],"empty")
    def test_no_reuse(self):
        self.assertIsNone(self.s([[2],[2]])[0])
    def test_order(self):
        self.assertEqual(self.s([[2,1],[2,1]])[0],(1,2))
    def test_width(self):
        with self.assertRaises(ValueError): self.s([[1]],False)
    def test_boundary(self):
        for x in ([],[[0]],[[True]],[[25]]):
            with self.assertRaises(ValueError): validate({"allowed":x})
