import json,itertools,unittest
from pathlib import Path
from main import project
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestView(unittest.TestCase):
    def test_reasons(self):
        self.assertEqual([project(x,cfg)['reason'] for x in cases],[None,'shape','source','reference','reference','label','size'])
    def test_empty(self):
        for x in cases[1:]:
            self.assertEqual(project(x,cfg)['annotations'],[])
    def test_mixed(self):
        self.assertEqual(project(['attachment7',3,[cases[0][2][0],cases[1][2][0]]],cfg)['annotations'],[])
    def test_length(self):
        self.assertEqual(project(['attachment7',3,[{}]*3],cfg)['reason'],'size')
    def test_matrix(self):
        for s,r,p,l,e in itertools.product(['attachment7','other'],[2,3],['p1','p2','p3'],['delivery','contact','other','assign'],[0,1]):
            item=dict(span=p,label=l)
            if e:
                item['desk']='shipping'
            v=project([s,r,[item]],cfg)
            self.assertEqual(v['mode']=='preview',s=='attachment7' and r==3 and p!='p3' and l!='assign' and not e)
            self.assertEqual(set(v),{'mode','reason','annotations'})
