from itertools import product
from pathlib import Path
import json
import unittest
from main import execute,CycleError

C=json.loads(Path("config.json").read_text())


class DAGTests(unittest.TestCase):
    def test_masks(self):
        for width in range(1,5):
            for mask in product([0,1],repeat=5):
                fail={k for k,b in zip(C["deps"],mask) if b}
                r=execute(fail,dict(C,width=width))
                seen=set()
                for wave in r["waves"]:
                    self.assertLessEqual(len(wave),width)
                    for k in wave:
                        self.assertNotIn(k,seen)
                        self.assertTrue(set(C["deps"][k]) <= seen-fail)
                    seen.update(wave)
                self.assertEqual(set(r["failed"]),fail & seen)
                self.assertEqual(set(r["blocked"]),C["deps"].keys()-seen)
                for k in r["blocked"]:
                    self.assertFalse(set(C["deps"][k]) <= seen-fail)

    def test_cycle(self):
        with self.assertRaises(CycleError):
            execute([],dict(C,deps={"a":["b"],"b":["a"]}))

    def test_unknown(self):
        with self.assertRaises(ValueError):
            execute([],dict(C,deps={"a":["x"]}))

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            execute([],dict(C,deps={"a":[],"b":["a","a"]}))

    def test_width(self):
        for w in [0,-1,True,5]:
            with self.assertRaises(ValueError):
                execute([],dict(C,width=w))

    def test_parallel(self):
        self.assertEqual(execute([],C)["waves"],[["scope"],["diagnosis","terms"],["verify"],["draft"]])

    def test_failure(self):
        self.assertEqual(execute(["terms"],C)["blocked"],["draft","verify"])

    def test_independent(self):
        cfg=dict(C,deps={"a":[],"b":[],"c":["a"],"d":["b"]})
        self.assertEqual(execute(["a"],cfg)["waves"],[["a","b"],["d"]])
