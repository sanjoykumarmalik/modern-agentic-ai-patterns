from main import inspect,load
import unittest,itertools
class Paths(unittest.TestCase):
    def setUp(self):
        self.c=load("config")
    def test_examples(self):
        self.assertEqual([inspect(x,self.c)["result"] for x in load("cases")],"answered unexpected gap bound referred incomplete unexpected answered".split())
    def test_language(self):
        expected=set()
        for k in [1,2]:
            for last in ["reply","refer"]:
                expected.add(("open",)+("read",)*k+("check",last))
        for k in range(3):
            expected.add(("open",)+("read",)*k+("refer",))
        for n in range(6):
            for words in itertools.product(["open","read","check","reply","refer"],repeat=n):
                r=inspect(list(enumerate(words,1)),self.c)
                self.assertEqual(r["result"] in ("answered","referred"),words in expected)
    def test_index(self):
        self.assertEqual(inspect(load("cases")[2],self.c),{"result":"gap","at":2})
    def test_unknown(self):
        self.assertEqual(inspect([[1,"open"],[2,"other"]],self.c),{"result":"unexpected","at":2})
    def test_extra(self):
        self.assertEqual(inspect(load("cases")[6],self.c),{"result":"unexpected","at":5})
