import unittest,json,itertools
from pathlib import Path
from main import route,evaluate
cfg=json.loads(Path("config.json").read_text())
rows=json.loads(Path("cases.json").read_text())
class TestRoute(unittest.TestCase):
    def test_all(self):
        for s,v,c in itertools.product(range(101),[True,False],[cfg['cohort'],'new']):
            r=route((s,v,c),cfg)
            self.assertEqual(r=='accept',v and c==cfg['cohort'] and 90<=s<=98)
            if not v:
                self.assertEqual(r,'correct')
    def test_sparse(self):
        self.assertEqual(route(rows[0][:3],cfg),'review_sparse')
    def test_risk(self):
        self.assertEqual(route(rows[2][:3],dict(cfg,max_bps=99)),'review_risk')
    def test_results(self):
        r=evaluate(rows,cfg)
        self.assertEqual((r['accepted'],r['escaped']),(4,1))
    def test_label_leakage(self):
        changed=[[*r[:3],not r[-1]] for r in rows]
        self.assertEqual(evaluate(rows,cfg)['routes'],evaluate(changed,cfg)['routes'])
    def test_invalid(self):
        for s in [-1,101,True,0.95]:
            with self.assertRaises(ValueError):
                route((s,True,cfg['cohort']),cfg)
