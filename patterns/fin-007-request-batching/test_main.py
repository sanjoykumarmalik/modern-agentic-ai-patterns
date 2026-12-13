from main import batches,reconcile,load
import itertools,unittest
class Batch(unittest.TestCase):
    def setUp(self):
        self.c=load("config")
    def test_trace(self):
        self.assertEqual(batches(load("cases"),self.c),[[3,"east",["a","c","d"],"full"],[6,"west",["b"],"timer"],[6,"east",["e"],"capacity"],[7,"east",["g"],"oversize"],[8,"east",["f"],"duplicate"],[11,"east",["f"],"timer"],[16,"east",["h"],"timer"]])
    def test_grid(self):
        for delta,sizes in itertools.product([0,1,5,6],itertools.product([1,4,9],repeat=3)):
            rows=[[i*delta,"east",str(i),s] for i,s in enumerate(sizes)]
            out=batches(rows,self.c)
            self.assertEqual([k for _,_,ids,_ in out for k in ids],["0","1","2"])
            for t,_,ids,_ in out:
                self.assertLessEqual(sum(sizes[int(k)] for k in ids),10)
                self.assertTrue(all(0<=t-int(k)*delta<=5 for k in ids))
    def test_scope(self):
        self.assertEqual(len(batches([[0,"east","a",1],[0,"west","a",1]],self.c)),2)
    def test_order(self):
        self.assertEqual(reconcile(["a","c","d"],[("d","x"),("a","y")]),[("a","y"),("c",None),("d","x")])
    def test_bad(self):
        for p in [[("z","q")],[("a","x"),("a","x")]]:
            with self.assertRaises(ValueError):reconcile(["a"],p)
    def test_clock(self):
        with self.assertRaises(ValueError):batches([[2,"s","a",1],[1,"s","b",1]],self.c)
