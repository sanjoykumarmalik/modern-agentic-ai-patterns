import unittest,itertools,json
from pathlib import Path
from main import compare,audit
cfg=json.loads(Path("config.json").read_text())
rows=json.loads(Path("cases.json").read_text())
class TestCheck(unittest.TestCase):
    def test_matrix(self):
        claims=list(itertools.product(['required','unnecessary'],[1,4,48],['business','elapsed']))
        for a,b in itertools.product(claims,repeat=2):
            self.assertEqual(compare([*rows[0][0][:2],list(a),list(b),True],cfg)=='agree',a==b)
    def test_routes(self):
        self.assertEqual(audit(rows,cfg)['routes'],['agree','obligation','duration','basis','model_review','agree','source_review','unresolved'])
    def test_miss(self):
        self.assertEqual(audit(rows,cfg)['missed'],1)
    def test_loss(self):
        self.assertEqual(compare(rows[6][0],cfg),'source_review')
    def test_bad(self):
        for h in [0,True,49,1.5]:
            with self.assertRaises(ValueError):
                compare([*rows[0][0][:2],['required',h,'elapsed'],None,True],cfg)
    def test_alias(self):
        self.assertEqual(compare(rows[4][0],dict(cfg,verifier=cfg['producer'])),'model_review')
