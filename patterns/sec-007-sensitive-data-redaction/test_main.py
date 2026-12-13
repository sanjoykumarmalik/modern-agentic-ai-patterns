import unittest,json,itertools
from main import load,project

class Projection(unittest.TestCase):
    def setUp(self):
        self.cfg,self.rows=load("config"),load("cases")
    def test_replays(self):
        results=[project(x,self.cfg) for x in self.rows]
        self.assertEqual([x and x['band'] for x in results],['fast','slow',None,None,None,'slow','medium'])
        self.assertNotIn("SYN42",json.dumps(results))
        self.assertNotIn("example.invalid",json.dumps(results))
    def test_boundary(self):
        for v,b in zip([-1,0,99,100,999,1000,60000,60001],[None,'fast','fast','medium','medium','slow','slow',None]):
            r=project(dict(self.rows[0],ms=v),self.cfg)
            self.assertEqual(r and r['band'],b)
    def test_noninterference(self):
        for route,status,ms,note in itertools.product(["lookup","draft"],["ok","timeout","held"],[5,300,1800],[None,"SYN42",{"deep":["SYN42"]},42]):
            e=dict(route=route,status=status,ms=ms)
            self.assertEqual(project(dict(e,note=note,error=note,contact=note),self.cfg),project(e,self.cfg))
    def test_bad_shape(self):
        for e in [[],{},None,dict(self.rows[0],status=["ok"]),dict(self.rows[0],ms=2.0)]:
            self.assertIsNone(project(e,self.cfg))
    def test_output_domain(self):
        for e in self.rows:
            r=project(e,self.cfg)
            if r is not None:
                self.assertEqual(set(r),{"route","status","band"})
                self.assertIn(r["route"],{"lookup","draft"})
                self.assertIn(r["status"],{"ok","timeout","held"})
