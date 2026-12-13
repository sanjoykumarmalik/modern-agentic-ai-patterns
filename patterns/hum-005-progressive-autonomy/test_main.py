import unittest,json,itertools
from pathlib import Path
from main import assess
cfg=json.loads(Path('config.json').read_text())

class TestRelease(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(assess(['draft',200,1,0,True,True],cfg),'supervised')
    def test_ceiling(self):
        self.assertEqual(assess(['limited',200,0,0,True,True],cfg),'limited')
    def test_demotion(self):
        for n,e in [(199,0),(200,2)]:
            self.assertEqual(assess(['limited',n,e,0,True,True],cfg),'supervised')
    def test_no_signature(self):
        self.assertEqual(assess(['supervised',250,0,0,False,True],cfg),'supervised')
    def test_bad_evidence(self):
        for x in [(True,0,0),(200,0,1),(3,4,1),(-1,0,0)]:
            with self.assertRaises(ValueError):
                assess(['draft',*x,True,True],cfg)
    def test_matrix(self):
        levels=cfg['stages']
        for s,n,e,a,r in itertools.product(levels,[199,200,201],[0,1,2],[False,True],[False,True]):
            for c in range(e+1):
                result=assess([s,n,e,c,a,r],cfg)
                self.assertLessEqual(levels.index(result),levels.index(s)+1)
                if c or not r:
                    self.assertEqual(result,'draft')
                if result=='limited':
                    self.assertTrue(r and not c and n>=200 and e<=1 and (a or s=='limited'))
