import unittest,json,itertools
from pathlib import Path
from main import replay
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestQueue(unittest.TestCase):
    def test_states(self):
        self.assertEqual([replay(x,cfg)['state'] for x in cases],['closed','closed','closed','held','held','closed','held'])
    def test_receipt(self):
        self.assertEqual(replay(cases[2],cfg)['log'],['uncertain','block','reconciled'])
    def test_duplicate(self):
        self.assertEqual(replay(cases[5],cfg)['log'],['ack','ignore'])
    def test_limit(self):
        self.assertEqual(replay(cases[4],cfg)['log'][-1],'block')
    def test_out_of_order(self):
        with self.assertRaises(ValueError):
            replay(['approved_absent'],cfg)
    def test_matrix(self):
        for start,seq in itertools.product([['lost_ack'],['malformed'],['fault']*3],itertools.product(['unverified','receipt','approved_absent'],repeat=4)):
            history=start.copy()
            for step in seq:
                state=replay(history,cfg)['state']
                if state!='held':
                    break
                history.append(step)
            r=replay(history,cfg)
            if start==['lost_ack']:
                self.assertEqual(r['generation'],0)
                self.assertEqual(r['state']=='closed','receipt' in seq)
            else:
                self.assertEqual(r['generation'],int('approved_absent' in seq))
