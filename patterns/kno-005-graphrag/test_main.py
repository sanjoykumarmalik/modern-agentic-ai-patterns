import unittest,itertools
from main import CFG,index,reduce_groups,simulate
rows=CFG["reports"]
class Tests(unittest.TestCase):
    def test_subsets(self):
        for flags in itertools.product([0,1],repeat=7):
            subset=[r for r,f in zip(rows,flags) if f]
            groups=index(subset,"north")
            self.assertEqual(groups,index(subset[::-1]*2,"north"))
            for budget in range(3):
                out=reduce_groups(groups,budget)
                expected={}
                if len(groups)<=budget:
                    for theme in ["approval","timeout","signature"]:
                        ids=sorted(r[0] for r in subset if r[1]=="north" and r[-1]==theme)
                        if len(ids)>=2:expected[theme]=ids
                self.assertEqual(out["recurring"],expected)
    def test_isolation(self):
        self.assertEqual(len(index(rows,"north")),2)
        self.assertNotIn("restricted",str(index(rows,"north")))
    def test_bridge(self):
        self.assertEqual(len(index(rows+[["H","north","portal","scanner","link"]],"north")),1)
    def test_incomplete(self):
        self.assertEqual(simulate(["north",1,[]])["status"],"insufficient")
    def test_empty(self):
        self.assertEqual(reduce_groups({},1)["status"],"insufficient")
    def test_repeat(self):
        self.assertEqual(simulate(["north",2,[]])["recurring"]["approval"],["A","B","D"])
    def test_collision(self):
        with self.assertRaises(ValueError):index(rows+[["A","north","x","y","other"]],"north")
    def test_invalid(self):
        for n in [-1,True,6]:
            with self.assertRaises(ValueError):reduce_groups({},n)
    def test_delete(self):
        self.assertNotIn("timeout",simulate(["north",2,["E"]])["recurring"])
