import json,itertools,unittest
from pathlib import Path
from main import replay
cfg=json.loads(Path("config.json").read_text())
cases=json.loads(Path("cases.json").read_text())
class TestPressure(unittest.TestCase):
    def test_resume(self):
        self.assertEqual(replay(cases[0],cfg)['trace'][2],[3,4,0,'pause'])
    def test_outage(self):
        self.assertEqual(replay(cases[1],cfg)['trace'][-1],[0,4,7,'pause'])
    def test_drain(self):
        self.assertEqual(replay(cases[-1],cfg)['completed'],10)
    def test_threshold(self):
        with self.assertRaises(ValueError):
            replay([],dict(low=3,high=3))
    def test_negative(self):
        with self.assertRaises(ValueError):
            replay([[-1,2]],cfg)
    def test_matrix(self):
        for ticks in itertools.product(list(itertools.product([0,2,5],[0,1,4])),repeat=4):
            r=replay(ticks,cfg)
            b=u=done=0
            paused=False
            for (a,c),(p,buf,up,signal) in zip(ticks,r['trace']):
                done+=min(b,c)
                if paused and b-c>1:
                    self.assertEqual(p,0)
                self.assertEqual(b+u+a-min(c,b),buf+up)
                self.assertTrue(0<=buf<=4 and up>=0)
                b,u,paused=buf,up,signal=='pause'
            self.assertEqual(done,r['completed'])
