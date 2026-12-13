import unittest
from src.fleet import setup


class FleetTest(unittest.TestCase):
    def setUp(self):
        self.f,self.a,self.b=setup()
        self.f.admit("T7","desk7","scheduler","R1")

    def test_pin(self):
        self.f.publish("T7","scheduler",self.b)
        self.f.admit("T7","desk7","scheduler","R2")
        self.assertEqual(self.f.runs["T7","R1"].release,self.a)
        self.assertEqual(self.f.runs["T7","R2"].release,self.b)

    def test_rollback(self):
        self.f.publish("T7","scheduler",self.b)
        self.f.admit("T7","desk7","scheduler","R2")
        self.f.publish("T7","scheduler",self.a)
        self.assertEqual(self.f.runs["T7","R2"].release,self.b)

    def test_cross_tenant(self):
        with self.assertRaises(PermissionError):
            self.f.invoke("T8","desk7","R1","lookup")

    def test_cross_actor(self):
        with self.assertRaises(PermissionError):
            self.f.invoke("T7","desk8","R1","lookup")

    def test_denied(self):
        self.f.grants.remove(("T7","desk7","scheduler","lookup"))
        self.assertEqual(self.f.invoke("T7","desk7","R1","lookup"),"denied")
        self.assertEqual(self.f.used["T7","R1"],0)

    def test_intersection(self):
        self.f.grants.add(("T7","desk7","scheduler","directory"))
        self.assertEqual(self.f.invoke("T7","desk7","R1","directory"),"denied")
        self.f.publish("T7","scheduler",self.b)
        self.f.admit("T7","desk7","scheduler","R2")
        self.assertEqual(self.f.invoke("T7","desk7","R2","directory"),"admitted")

    def test_stop(self):
        self.f.disabled.add(("T7","scheduler"))
        self.assertEqual(self.f.invoke("T7","desk7","R1","lookup"),"stopped")
        with self.assertRaises(PermissionError):
            self.f.admit("T7","desk7","scheduler","R2")

    def test_budget(self):
        self.assertEqual([self.f.invoke("T7","desk7","R1","lookup") for _ in range(3)],
                         ["admitted","admitted","budget"])

    def test_duplicate_run(self):
        with self.assertRaises(ValueError):
            self.f.admit("T7","desk7","scheduler","R1")
