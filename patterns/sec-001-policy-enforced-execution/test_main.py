import json,unittest,itertools
from pathlib import Path
from main import apply
cfg=json.loads(Path('config.json').read_text())
cases=json.loads(Path('cases.json').read_text())
class TestPolicy(unittest.TestCase):
    def test_decisions(self):
        self.assertEqual([apply(x,cfg)['decision'] for x in cases],['permit','mismatch','expired','conflict','scope','policy','unavailable'])
    def test_revocation(self):
        self.assertFalse(apply(cases[0],dict(cfg,allowed=[]))['written'])
    def test_wrong_payload(self):
        self.assertEqual(apply(cases[1],cfg)['desk'],'D2')
    def test_invalid_clock(self):
        with self.assertRaises(ValueError):
            apply(cases[0][:6]+[True,True],cfg)
    def test_unknown(self):
        self.assertFalse(apply(cases[0][:-1]+[None],cfg)['written'])
    def test_matrix(self):
        for row in itertools.product(['buyer7','other'],['north','south'],['assign','close'],['V17','V18'],['F9','D3','Y'],[40,41],[59,60],[True,False]):
            r=apply(row,cfg)
            self.assertEqual(r['written'],list(row)==cases[0])
            self.assertEqual(r['desk'],'F9' if r['written'] else 'D2')
