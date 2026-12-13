import unittest,json,itertools
from pathlib import Path
from main import run
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestRepair(unittest.TestCase):
    def test_fixture(self):
        self.assertEqual([run(x,cfg)['status'] for x in cases],['pass','budget','pass','ask_owner','stalled','pass'])
    def test_feedback(self):
        self.assertEqual(run(cases[0],cfg)['trace'],[{'deadline':'absent','fallback':'absent'},{'fallback':'absent'},{}])
    def test_conflict(self):
        self.assertEqual(run(cases[2],cfg)['trace'][0]['owner'],'conflict')
    def test_bad_data(self):
        for d in [{'x':'a'},{'owner':' '},{'deadline':True}]:
            with self.assertRaises(ValueError):
                run([d,{},'single'],cfg)
    def test_budget(self):
        with self.assertRaises(ValueError):
            run(cases[0],dict(cfg,max_reviews=0))
    def test_matrix(self):
        facts=cases[0][1]
        for values in itertools.product(range(3),repeat=4):
            d={k:(v if x==1 else 'bad') for (k,v),x in zip(facts.items(),values) if x}
            bad=4-values.count(1)
            for mode in ('batch','single','stuck'):
                r=run([d,facts,mode],cfg)
                self.assertLessEqual(len(r['trace']),3)
                self.assertEqual(r['status']=='pass',mode=='batch' or bad==0 or (mode=='single' and bad<=2))
                if r['status']=='pass':
                    self.assertEqual(r['draft'],facts)
