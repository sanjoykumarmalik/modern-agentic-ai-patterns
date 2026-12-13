import unittest, json
from src.demo import run
from pathlib import Path
def read(p):
    return json.loads(Path(p).read_text())
cases = read('examples/input.json')
expected = read('examples/expected.json')
cfg = read('config.json')
class TestReplay(unittest.TestCase):
    pass
def replay(i):
    def test(self):
        self.assertEqual(run(cases[i], cfg), expected[i])
    return test
for i in range(len(cases)):
    setattr(TestReplay, 'test_case_%02d' % i, replay(i))

class Translation(unittest.TestCase):
    def test_unsupported_customer_scope(self):
        self.assertEqual(run(cases[0],dict(cfg,tenant='south'))['request'],None)
    def test_provider_in_query(self):
        self.assertEqual(run(dict(cases[0],query={'customer_id':'C01','adapter':'beta'}),cfg)['status'],'invalid')
    def test_bool_stage(self):
        self.assertEqual(run(dict(cases[1],reply=dict(cases[1]['reply'],phase=True)),cfg)['status'],'malformed')
    def test_wrong_contact(self):
        self.assertEqual(run(dict(cases[0],query={'customer_id':'C02'}),cfg)['status'],'mismatch')
    def test_leading_zero(self):
        self.assertEqual(run(cases[1],cfg)['lead']['customer_id'],'C01')
