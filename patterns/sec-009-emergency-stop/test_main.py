from main import Gate,load
import itertools,unittest

class Stop(unittest.TestCase):
    def setUp(self):
        self.g=Gate(load("config"))
    def test_trace(self):
        self.assertEqual([self.g.step(x) for x in load("cases")],
          "admitted admitted committed stopped held held admitted committed resumed fenced admitted committed already_done".split())
    def test_orders(self):
        for ops in itertools.product(["admit","stop","resume","commit"],repeat=5):
            gate=Gate({"east":1})
            open_now=True
            accepted=False
            valid=False
            done=False
            for op in ops:
                result=gate.step([op,"east","x"])
                if op=="stop":
                    open_now=valid=False
                elif op=="resume":
                    open_now=True
                elif op=="admit" and open_now and not accepted:
                    accepted=valid=True
                elif op=="commit":
                    self.assertEqual(result=="committed",valid and open_now and not done,ops)
                    done=done or result=="committed"
    def test_wrong_scope(self):
        self.g.step(["admit","east","x"])
        self.assertEqual(self.g.step(["commit","west","x"]),"fenced")
    def test_invalid(self):
        self.assertEqual(self.g.step(["resume","missing","x"]),"unknown_scope")
        self.assertEqual(self.g.step(["skip","east","x"]),"invalid")
    def test_repeat(self):
        for op in ["stop","resume"]:
            self.g.step([op,"east","control"])
            self.assertEqual(self.g.step([op,"east","control"]),"unchanged")
        self.assertEqual(self.g.epoch["east"],3)
