import unittest,json
from pathlib import Path
from main import verify
cases=json.loads(Path('cases.json').read_text())
class TestHarness(unittest.TestCase):
    def test_correct(self):
        self.assertEqual(verify('correct',cases)['status'],'pass')
    def test_late(self):
        self.assertEqual([x[0] for x in verify('late',cases)['failures']],['edge','history'])
    def test_repeat(self):
        self.assertEqual([x[0] for x in verify('repeat',cases)['failures']],['redelivery','history'])
    def test_fault(self):
        self.assertEqual(len(verify('broken',cases)['failures']),6)
    def test_empty(self):
        for invalid in [[],cases+cases,[['x',[[200,True]],[]]]]:
            with self.assertRaises(ValueError):
                verify('correct',invalid)
    def test_budget(self):
        with self.assertRaises(ValueError):
            verify('correct',[['x',[[0,True]]*21,['wait']*21]])
    def test_clock(self):
        for t in range(481):
            for pending in [True,False]:
                expected=['transfer','wait'] if pending and t//60>=4 else ['wait','wait']
                self.assertEqual(verify('correct',[['probe',[[t,pending]]*2,expected]])['status'],'pass')
