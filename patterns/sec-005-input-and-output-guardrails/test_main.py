from main import decide
import itertools,json,unittest
from pathlib import Path
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestControls(unittest.TestCase):
    def test_cases(self):
        self.assertEqual([decide(x,cfg)['route'] for x in cases],['release','block_input','review_input','block_output','review_output','review_output','await_approval'])
    def test_matrix(self):
        signals=['allow','review','block',None,'unknown']
        for a,b,c in itertools.product(signals,signals,[False,True,None]):
            r=decide([a,b,c],cfg)
            self.assertEqual(r['release'],a==b=='allow' and c is True)
            self.assertEqual(r['generated'],a=='allow')
    def test_optional(self):
        self.assertTrue(decide(cases[-1],dict(requires_review=False))['release'])
    def test_wrong_type(self):
        self.assertFalse(decide(['allow','allow',1],cfg)['release'])
    def test_no_inference(self):
        from main import screen
        self.assertEqual(screen("hold",self.fail,lambda *_:'block',self.fail,cfg)[1],None)
    def test_timeout(self):
        from main import screen
        def inspect(stage,text):
            if stage=='output': raise TimeoutError()
            return 'allow'
        self.assertEqual(screen("ok",lambda x:"hidden",inspect,self.fail,cfg)[0]["route"],"review_output")
    def test_same_body(self):
        from main import screen
        self.assertEqual(screen("ok",lambda x:"Ready",lambda *_:'allow',lambda x:x=="Ready",cfg)[1],"Ready")
