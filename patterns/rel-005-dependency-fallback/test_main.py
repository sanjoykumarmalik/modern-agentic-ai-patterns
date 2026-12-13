import unittest,itertools,json
from pathlib import Path
from main import resolve
cfg=json.loads(Path('config.json').read_text())
cases=json.loads(Path('cases.json').read_text())
class TestFallback(unittest.TestCase):
    def test_routes(self):
        self.assertEqual([resolve(x,cfg)['route'] for x in cases],['primary','secondary','stop','policy','incompatible','deadline','stale','isolate','unavailable'])
    def test_deny(self):
        self.assertEqual(resolve(cases[2],cfg)['secondary_calls'],0)
    def test_tenant(self):
        self.assertIsNone(resolve(cases[7],cfg)['value'])
    def test_contract(self):
        r=resolve([*cases[1][:-1],['north','V17',42,0,'unknown']],cfg)
        self.assertEqual(r['route'],'invalid')
    def test_scope(self):
        self.assertEqual(resolve([*cases[1][:-1],['north','V18',42,0,'pending']],cfg)['route'],'isolate')
    def test_matrix(self):
        for p,a,s,c,b,t,r,h in itertools.product(['outage','denied','ok'],[True,False],['case-read-v2','old'],[True,False],[159,160],['north','south'],[40,41],[29,30]):
            out=resolve([p,a,s,c,b,[t,'V17',r,h,'closed']],cfg)
            call=p=='outage' and a and s!='old' and c and b==160
            self.assertEqual(out['secondary_calls'],int(call))
            self.assertEqual(out['value']=='closed',call and t=='north' and r==41 and h==29)
