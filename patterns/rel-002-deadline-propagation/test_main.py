from main import execute
import unittest,json,itertools
from pathlib import Path
cfg=json.loads(Path('config.json').read_text())
cases=json.loads(Path('cases.json').read_text())
class TestDeadline(unittest.TestCase):
    def test_cases(self):
        self.assertEqual([execute(x,cfg)['status'] for x in cases],['complete','timeout','cancelled','cancelled','skip','timeout','complete'])
    def test_final(self):
        self.assertEqual(execute(cases[0],cfg)['calls'][-1],['compose',470,250])
    def test_queue(self):
        self.assertEqual(len(execute(cases[3],cfg)['calls']),1)
    def test_exact(self):
        self.assertEqual(execute(cases[-1],cfg)['left'],80)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            execute([True,None,[]],cfg)
    def test_matrix(self):
        for b,q,w,c in itertools.product(range(0,1001,25),[0,60,800],[0,100,500],[None,0,200,650]):
            r=execute([b,c,[[q,w]]*3],cfg)
            self.assertLessEqual(r['elapsed'],max(0,min(800,b)-80))
            if c is not None:
                self.assertLessEqual(r['elapsed'],c)
            for name,start,slot in r['calls']:
                self.assertLessEqual(start+slot+80,min(800,b))
                self.assertTrue(50<=slot<=cfg['caps'][name])
                if c is not None:
                    self.assertLess(start,c)
