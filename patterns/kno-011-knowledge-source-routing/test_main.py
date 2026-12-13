import json
from datetime import date,timedelta
from pathlib import Path
import unittest
from main import route


class TestRouting(unittest.TestCase):
    def setUp(self):
        self.cfg = json.loads(Path("config.json").read_text())

    def test_calendar(self):
        for i in range(730):
            d = date(2025,1,1)+timedelta(days=i)
            for label, expected in [("steps","manual"),("coverage","terms"+str(d.year)[-2:])]:
                self.assertEqual(route(label,d.isoformat(),[],self.cfg),
                                 {"state":"selected","source":expected})

    def test_reject_dates(self):
        for bad in [None,"2026-02-29","20260101","2026-W05-3"]:
            self.assertEqual(route("steps",bad,[],self.cfg)["state"],"clarify")

    def test_missing(self):
        self.assertEqual(route("coverage","2027-01-01",[],self.cfg),{"state":"review"})

    def test_overlap_before_grants(self):
        self.cfg["catalog"].append([*self.cfg["catalog"][1][:-1],"other"])
        self.assertEqual(route("coverage","2026-01-01",[],self.cfg),{"state":"review"})

    def test_no_grant(self):
        self.cfg["grants"].remove("terms26")
        self.assertEqual(route("coverage","2026-01-01",[],self.cfg),{"state":"review"})

    def test_outage(self):
        self.assertEqual(route("coverage","2026-01-01",["terms26"],self.cfg),{"state":"unavailable"})

    def test_product(self):
        self.cfg["product"]="S40"
        self.assertEqual(route("steps","2026-01-01",[],self.cfg),{"state":"review"})

    def test_label(self):
        for x in ["manual","steps and coverage",{},None]:
            self.assertEqual(route(x,"2026-01-01",[],self.cfg),{"state":"clarify"})
