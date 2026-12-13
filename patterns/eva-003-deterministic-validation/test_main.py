import json,itertools,unittest
from pathlib import Path
from main import validate,unique
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestInvoice(unittest.TestCase):
    def test_cases(self):
        self.assertEqual([validate(d,cfg) for d in cases],['pass','sum_mismatch','duplicate','incomplete','source_mismatch','currency','pass'])
    def test_json(self):
        with self.assertRaises(ValueError):
            json.loads('{"total":4,"total":5}',object_pairs_hook=unique)
    def test_amount(self):
        for x in [True,-1,None,1.0,'1',10000001]:
            self.assertEqual(validate(dict(cases[0],total=x),cfg),'amount')
    def test_size(self):
        for lines in [[],[['L1',0]]*101]:
            self.assertEqual(validate(dict(cases[0],lines=lines),cfg),'lines')
    def test_identity(self):
        self.assertEqual(validate(dict(cases[0],lines=[['L3',12500]]),cfg),'unknown_line')
    def test_shape(self):
        self.assertEqual(validate(dict(cases[0],tax=0),cfg),'shape')
    def test_matrix(self):
        for a,b,t in itertools.product(range(-3,4),repeat=3):
            d=dict(cases[0],lines=[['L2',4500+b],['L1',8000+a]],total=12500+t)
            self.assertEqual(validate(d,cfg)=='pass',t==0 and a==-b)
