import unittest,itertools
from main import search,fuse
class Tests(unittest.TestCase):
    def test_permutations(self):
        lists=[p for n in range(4) for p in itertools.permutations("ABC",n)]
        for a,b in itertools.product(lists,repeat=2):
            out=fuse([a,b],60)
            self.assertEqual(out,fuse([b,a],60))
            self.assertEqual(out,fuse([a+a,b+b],60))
            self.assertEqual(set(out),set(a+b))
    def test_ranks(self):
        self.assertEqual(search(["north","E17 scanner",[1,0],""]),
         {"lexical":["A","B"],"vector":["C","A"],"fused":["A","C","B"]})
    def test_code(self):
        self.assertEqual(search(["north","E17",[1,0],"e17"])["fused"],["A","B"])
    def test_tie(self):self.assertEqual(fuse([["B"],["A"]],60),["A","B"])
    def test_empty(self):self.assertEqual(fuse([[],[]],60),[])
    def test_zero(self):
        with self.assertRaises(ValueError):search(["north","E17",[0,0],""])
    def test_constant(self):
        with self.assertRaises(ValueError):fuse([],0)
    def test_scope(self):
        self.assertEqual(search(["south","E17",[1,0],""])["fused"],["D"])
    def test_mismatch(self):
        with self.assertRaises(ValueError):search(["north","E170",[1,0],"e17"])
