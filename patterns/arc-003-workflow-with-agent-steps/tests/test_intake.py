from src.intake import process,cases
import unittest


class Intake(unittest.TestCase):
    def test_fixtures(self):
        for c in cases():
            self.assertEqual(process(c)["queue"],c["expected"])

    def test_protected(self):
        self.assertEqual(process(cases()[3],lambda _:self.fail())["calls"],0)

    def test_invalid(self):
        for result in (None,{"queue":"payables"},{"category":"invoice"},{"read":"update"}):
            self.assertEqual(process(cases()[1],lambda v:result)["queue"],"manual")

    def test_second_read(self):
        self.assertEqual(process(cases()[1],lambda v:{"read":"invoice_ref"})["queue"],"manual")

    def test_evidence(self):
        c=cases()[1]
        seq=iter([{"read":"invoice_ref"},{"category":"delivery"}])
        self.assertEqual(process(c,lambda _:next(seq))["queue"],"manual")

    def test_denied(self):
        c=cases()[1]
        c["authorized"]=False
        self.assertEqual(process(c)["queue"],"denied")

    def test_timeout(self):
        def timeout(_):
            raise TimeoutError
        self.assertEqual(process(cases()[1],timeout)["queue"],"manual")

    def test_unauthorized_queue(self):
        self.assertEqual(process(cases()[5])["queue"],"manual")
