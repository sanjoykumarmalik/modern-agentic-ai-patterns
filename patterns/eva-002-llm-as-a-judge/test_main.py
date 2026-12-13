from main import decide,evaluate
import unittest,json,itertools
from pathlib import Path
cfg=json.loads(Path("config.json").read_text())
rows=json.loads(Path("cases.json").read_text())
class TestJudge(unittest.TestCase):
    def test_orders(self):
        for pair in itertools.product(['A','B','tie','unknown'],repeat=2):
            expected={('A','B'):'A',('B','A'):'B',('tie','tie'):'tie'}.get(pair,'review')
            self.assertEqual(decide(list(pair)),expected)
    def test_counts(self):
        r=evaluate(rows,cfg)
        self.assertEqual((r['scored'],r['correct'],r['review'],r['errors'],r['gate']),(6,5,2,1,'hold'))
    def test_perfect(self):
        fixed=rows[:4]+[['Q5',['A','B'],'A']]+rows[5:]
        self.assertEqual(evaluate(fixed,cfg)['gate'],'pass')
    def test_coverage(self):
        self.assertEqual(evaluate([[str(i),['A','A'],'A'] for i in range(8)],cfg)['gate'],'hold')
    def test_empty(self):
        self.assertEqual(evaluate([],cfg)['gate'],'hold')
    def test_bad(self):
        for v in [['A'],['A','C'],['A','B','A']]:
            with self.assertRaises(ValueError):
                decide(v)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            evaluate(rows+rows,cfg)
