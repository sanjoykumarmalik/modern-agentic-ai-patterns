import unittest
from src.route import cases, route


class Routing(unittest.TestCase):
    def test_labels(self):
        for c in cases():
            self.assertEqual(route(c)["queue"],c["expected"])

    def test_bypass(self):
        for i in [0,1,2,3,4,8,9,10]:
            route(cases()[i],lambda _:self.fail())

    def test_missing(self):
        for field in ("protected","policy","proof","scope_ok","note","days","standard_item"):
            c=cases()[0]
            del c[field]
            self.assertNotEqual(route(c)["path"],"fast")

    def test_boundary(self):
        self.assertEqual(route(cases()[1])["path"],"fast")
        self.assertEqual(route(cases()[2])["path"],"hold")

    def test_conflict(self):
        self.assertEqual(route(cases()[5])["path"],"interpret")

    def test_extra(self):
        self.assertEqual(route(cases()[5],lambda _:{"topic":"damage","refund":True})["queue"],"review")

    def test_timeout(self):
        def slow(_):
            raise TimeoutError
        self.assertEqual(route(cases()[5],slow)["queue"],"review")

    def test_negative(self):
        self.assertEqual(route(cases()[-1])["queue"],"review")
