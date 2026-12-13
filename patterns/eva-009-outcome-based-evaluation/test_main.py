import unittest,itertools,json
from pathlib import Path
from main import measure
cfg=json.loads(Path("config.json").read_text())
rows=json.loads(Path("cases.json").read_text())
class TestResults(unittest.TestCase):
    def test_counts(self):
        r=measure(rows,cfg)
        self.assertEqual((r['eligible'],r['mature'],r['durable']),(7,6,2))
    def test_outcomes(self):
        self.assertEqual(list(measure(rows,cfg)['outcomes'].values()),['durable','rework','late_or_open','pending','rework','durable','late_or_open'])
    def test_conflict(self):
        with self.assertRaises(ValueError):
            measure([['x',['r'],[['e',1,'close'],['e',2,'close']],99]],cfg)
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            measure(rows+rows,cfg)
    def test_empty(self):
        self.assertEqual(measure([],cfg)['mature'],0)
    def test_matrix(self):
        for close,reopen,wm in itertools.product(range(23,27),range(94,99),range(94,99)):
            events=[['a',close,'close'],['b',reopen,'reopen']]
            for order in [events,events[::-1]]:
                r=measure([['x',['r1','r2'],order,wm]],cfg)
                self.assertEqual(r['durable']==1,wm>=96 and close<=24 and reopen>96)
