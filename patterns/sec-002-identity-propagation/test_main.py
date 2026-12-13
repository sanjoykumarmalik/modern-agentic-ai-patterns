import json,itertools,unittest
from pathlib import Path
from main import trace
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestIdentity(unittest.TestCase):
    def test_cases(self):
        self.assertEqual([trace(x,cfg)['status'] for x in cases],['attributed','unverified','binding','binding','continuity','continuity','expired','path'])
    def test_actors(self):
        self.assertEqual(trace(cases[0],cfg)['actors'],['portal','worker'])
    def test_order(self):
        self.assertEqual(trace(cases[0][::-1],cfg)['status'],'binding')
    def test_invalid(self):
        self.assertEqual(trace([[1,*cases[0][0][1:]],cases[0][1]],cfg)['status'],'unverified')
    def test_suppression(self):
        for x in cases[1:]:
            self.assertIsNone(trace(x,cfg)['subject'])
    def test_matrix(self):
        a,b=cases[0]
        for row in itertools.product(*zip(b,[False,'other','buyer8','portal','portal','worker','south',60])):
            self.assertEqual(trace([a,row],cfg)['status']=='attributed',list(row)==b)
