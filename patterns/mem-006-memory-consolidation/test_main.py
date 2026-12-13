import unittest,itertools,json
from pathlib import Path
from main import reconcile, CONFIG
def run(rows): return reconcile(rows,CONFIG)
a=["a","portal",2,"email"]
b=["b","desk",2,"email"]
w=["w","desk",2,"withdraw"]
class Tests(unittest.TestCase):
    def test_statuses(self):
        cases=json.loads(Path("cases.json").read_text())
        self.assertEqual([run(x)["status"] for x in cases],
                         "hold hold hold hold publish review suppress hold publish".split())
    def test_value(self):
        self.assertEqual(run([b,a,a]),dict(epoch=2,status="publish",value="email",evidence=["a","b"]))
    def test_collision(self):
        with self.assertRaises(ValueError):run([a,["a","desk",2,"paper"]])
    def test_limit(self):
        self.assertEqual(run([a]*64),run([a]))
        with self.assertRaises(ValueError):run([a]*65)
    def test_invalid(self):
        for bad in [None,{},[],["","desk",1,"paper"],["x","robot",1,"email"],
                    ["x","desk",True,"paper"],["x","desk",1,"send"]]:
            with self.assertRaises(ValueError):run([bad])
    def test_histories(self):
        for k in range(5):
            for seq in itertools.product([a,b,w,["d","portal",3,"paper"]],repeat=k):
                out=run(list(seq))
                self.assertEqual(out,run(list(reversed(seq))*2))
                if out["epoch"]==3:self.assertEqual(out["status"],"hold")
                elif w in seq:self.assertEqual(out["status"],"suppress")
                else:self.assertEqual(out["status"],"publish" if a in seq and b in seq else "hold")
    def test_majority(self):
        self.assertEqual(run([a,b,["z","branch",2,"paper"]])["status"],"review")
    def test_withdraw(self):
        self.assertIsNone(run([a,b,w])["value"])
