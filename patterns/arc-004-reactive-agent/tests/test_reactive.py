import unittest
from src.reactive import cases,Receiver


class Reactive(unittest.TestCase):
    def setUp(self):
        self.r=Receiver()
        self.a=cases()

    def test_stream(self):
        self.assertEqual([self.r.receive(e,100) for e in self.a],
                         ["supplies","duplicate","connectivity","obsolete","conflict","time_review","review"])

    def test_suppress(self):
        self.r.receive(self.a[2],100)
        self.assertEqual(self.r.receive(self.a[2],100,lambda _:self.fail()),"duplicate")

    def test_scope(self):
        self.assertEqual(self.r.receive(dict(self.a[0],tenant="T8"),100),"invalid")

    def test_future(self):
        self.assertEqual(self.r.receive(dict(self.a[0],at=101),100),"time_review")

    def test_boundary(self):
        self.assertEqual(self.r.receive(dict(self.a[0],at=40),100),"supplies")

    def test_action(self):
        self.assertEqual(self.r.receive(self.a[2],100,lambda _:{"kind":"restart"}),"review")

    def test_timeout(self):
        def timeout(_):
            raise TimeoutError
        self.assertEqual(self.r.receive(self.a[2],100,timeout),"review")

    def test_new_receiver_forgets(self):
        self.r.receive(self.a[0],100)
        self.assertEqual(Receiver().receive(self.a[0],100),"supplies")
