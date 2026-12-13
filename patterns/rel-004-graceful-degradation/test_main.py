import unittest,itertools,json
from pathlib import Path
from main import respond
cfg=json.loads(Path('config.json').read_text())
cases=json.loads(Path('cases.json').read_text())
class TestLimited(unittest.TestCase):
    def test_modes(self):
        self.assertEqual([respond(x,cfg)['mode'] for x in cases],['full','record','guide','unavailable','restricted','unavailable','unavailable'])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            respond([True,'approved',True,True,0,True],cfg)
    def test_auth(self):
        self.assertEqual(respond(cases[4],cfg),respond([False,None,False,False,1,False],cfg))
    def test_negative(self):
        with self.assertRaises(ValueError):
            respond([True,None,True,True,-2,True],cfg)
    def test_matrix(self):
        for a,s,g,h,t,k in itertools.product([True,False],[None,'pending','closed'],[True,False],[True,False],[0,59,60,61],[True,False]):
            r=respond([a,s,g,h,t,k],cfg)
            self.assertEqual(r['status'],s if a else None)
            self.assertEqual(bool(r['link']),a and s is None and h and t<60 and k)
            self.assertFalse(r['can_submit'])
            self.assertEqual(r['mode']=='full',a and s is not None and g)
