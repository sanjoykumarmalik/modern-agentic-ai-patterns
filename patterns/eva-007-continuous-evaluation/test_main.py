import unittest,json,itertools
from pathlib import Path
from main import selected,assess
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestMonitor(unittest.TestCase):
    def test_windows(self):
        self.assertEqual([assess(x,cfg)['decision'] for x in cases],['within','within','alert','pending','within','insufficient'])
    def test_order(self):
        for x in cases:
            self.assertEqual(assess(x,cfg),assess(x[::-1],cfg))
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            assess(cases[0]*2,cfg)
    def test_rubric(self):
        with self.assertRaises(ValueError):
            assess([['a','R3','pass']],cfg)
    def test_empty(self):
        self.assertEqual(assess([],cfg)['decision'],'insufficient')
    def test_selection(self):
        self.assertFalse(selected('x',dict(cfg,percent=0)))
        self.assertTrue(selected('x',dict(cfg,percent=100)))
    def test_matrix(self):
        for labels in itertools.product(['pass','fail',None],repeat=5):
            x=[[str(i),'R4',v] for i,v in enumerate(labels)]
            actual=assess(x,dict(cfg,percent=100))['decision']
            expected='within' if labels.count('pass')>=4 else 'alert' if labels.count('fail')>=2 else 'pending'
            self.assertEqual(actual,expected)
