import unittest,itertools,json
from pathlib import Path
from main import run
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestPools(unittest.TestCase):
    def test_isolation(self):
        self.assertEqual(run(cases[0],cfg,True)['deferred'],['a','b'])
        self.assertEqual(run(cases[0],cfg,False)['deferred'],['r2','r3'])
    def test_idle(self):
        self.assertEqual(run(cases[1],cfg,False)['deferred'],['c'])
    def test_boundary(self):
        self.assertEqual(run(cases[2],cfg,False)['accepted'],['r1','r3'])
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            run([cases[0][0]]*2,cfg,False)
    def test_unknown(self):
        with self.assertRaises(ValueError):
            run([[0,'x','super',1]],cfg,False)
    def test_matrix(self):
        for lanes in itertools.product(['live','repair'],repeat=8):
            rows=[[0,str(i),lane,10] for i,lane in enumerate(lanes)]
            r=run(rows,cfg,False)
            for lane,slots in cfg['slots'].items():
                self.assertEqual(sum(lanes[int(i)]==lane for i in r['accepted']),min(slots,lanes.count(lane)))
            self.assertEqual(len(r['deferred'])+len(r['accepted']),8)
