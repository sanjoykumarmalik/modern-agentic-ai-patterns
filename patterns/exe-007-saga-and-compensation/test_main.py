from itertools import product
from pathlib import Path
import json
import unittest
from main import saga

C=json.loads(Path("config.json").read_text())


class SagaTests(unittest.TestCase):
    def test_matrix(self):
        for failure,blocked in product([""]+C["steps"],["","release_slot","return_kit"]):
            r=saga(failure,blocked,C)
            completed=C["steps"][:C["steps"].index(failure)] if failure else C["steps"]
            undone=[{"return_kit":"kit","release_slot":"slot"}[x] for x in r["actions"]]
            self.assertEqual(completed,r["open"]+undone[::-1])
            self.assertNotIn(blocked,r["actions"])

    def test_reverse(self):
        self.assertEqual(saga("confirm","",C)["actions"],["return_kit","release_slot"])

    def test_repair(self):
        self.assertEqual(saga("confirm","release_slot",C)["open"],["slot"])

    def test_stop(self):
        self.assertEqual(saga("confirm","return_kit",C)["open"],["slot","kit"])

    def test_unknown(self):
        for i,s in enumerate(C["steps"]):
            self.assertEqual(saga("?"+s,"",C),{"state":"unknown","open":C["steps"][:i],"probe":s})

    def test_committed(self):
        self.assertEqual(saga("","",C)["state"],"confirmed")

    def test_bad(self):
        with self.assertRaises(ValueError):saga("typo","",C)
