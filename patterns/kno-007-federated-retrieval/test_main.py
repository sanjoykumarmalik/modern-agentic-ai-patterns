import unittest,itertools,json
from unittest.mock import patch
from pathlib import Path
from main import simulate,merge,adapter,SOURCES
scope=["north","D",4]
class Tests(unittest.TestCase):
    def test_matrix(self):
        for a,b,c in itertools.product(["ok","denied","empty","timeout","foreign","stale"],repeat=3):
            modes=[a,b,c]
            out=simulate([modes,SOURCES])
            state=("blocked" if set(modes)&{"foreign","stale"} else
                   "incomplete" if (a,b)!=("ok","ok") else
                   "complete" if c=="ok" else "limited")
            self.assertEqual(out["state"],state)
            if state in ("blocked","incomplete"):self.assertFalse(out["citations"])
    def test_order(self):
        for order in itertools.permutations(SOURCES):
            out=merge({s:adapter(s,"ok") for s in order},scope)
            self.assertEqual(out["citations"],["incident/17","policy/17","training/17"])
    def test_no_access(self):
        with patch("main.adapter") as f:
            simulate([["ok"]*3,[]])
            f.assert_not_called()
    def test_skip(self):
        with patch("main.adapter",wraps=adapter) as f:
            simulate([["ok"]*3,["training"]])
            f.assert_called_once_with("training","ok")
    def test_wrong_field(self):
        self.assertEqual(merge({"policy":adapter("training","ok")},scope)["state"],"blocked")
    def test_invalid(self):
        with self.assertRaises(ValueError):simulate([["ok"]*3,["unknown"]])
    def test_empty_timeout(self):
        self.assertEqual(adapter("policy","empty"),("empty",None))
        with self.assertRaises(TimeoutError):adapter("policy","timeout")
    def test_cases(self):
        rows=json.loads(Path("cases.json").read_text())
        self.assertEqual([simulate(x)["state"] for x in rows],
        "complete limited incomplete incomplete limited incomplete incomplete blocked blocked incomplete".split())
    def test_wrong_case(self):
        self.assertEqual(merge({"policy":adapter("policy","ok")},["north","E",4])["state"],"blocked")
