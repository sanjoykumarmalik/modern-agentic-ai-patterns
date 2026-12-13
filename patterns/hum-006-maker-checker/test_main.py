import unittest,itertools,json
from pathlib import Path
from main import review
cfg=json.loads(Path('config.json').read_text())
class TestDesk(unittest.TestCase):
    def test_alias(self):
        self.assertEqual(review(['m1','alt',7,'approve',0,40],cfg),'self_review')
    def test_role(self):
        self.assertEqual(review(['m1','trainee',7,'approve',0,40],cfg),'forbidden')
    def test_unknown(self):
        self.assertEqual(review(['m1','bot',7,'approve',0,40],cfg),'unknown')
    def test_reject(self):
        self.assertEqual(review(['m1','c2',7,'reject',59,40],cfg),'rejected')
    def test_type(self):
        with self.assertRaises(ValueError):
            review(['m1','c2',7,'approve',False,40],cfg)
    def test_verdict(self):
        with self.assertRaises(ValueError):
            review(['m1','c2',7,'maybe',0,40],cfg)
    def test_matrix(self):
        for row in itertools.product(cfg['accounts'],cfg['accounts'],[6,7],['approve','reject'],[59,60],[40,41]):
            self.assertEqual(review(row,cfg)=='ready',row[:2] in [('m1','c2'),('trainee','alt'),('trainee','c2')] and row[2:]==(7,'approve',59,40))
