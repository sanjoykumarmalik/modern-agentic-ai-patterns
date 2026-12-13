import unittest
import json
from pathlib import Path
from main import decide

class Replay(unittest.TestCase):
    pass

def check(row):
    def test(self):
        before = json.dumps(row["inputs"])
        for _ in range(2):
            value = decide(*row["inputs"])
            self.assertEqual(json.dumps(value, sort_keys=True),
                             json.dumps(row["expected"], sort_keys=True))
            self.assertEqual(before, json.dumps(row["inputs"]))
    return test

for i, row in enumerate(json.loads(Path(__file__).with_name("cases.json").read_text())):
    setattr(Replay, "test_case_%02d" % (i+1), check(row))
