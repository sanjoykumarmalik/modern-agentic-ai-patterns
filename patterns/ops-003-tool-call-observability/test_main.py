import itertools
import json
import unittest
from main import close_call, project, samples

class Evidence(unittest.TestCase):
    def setUp(self):
        self.k, self.n, self.rows = next(samples())
        self.a, self.b = self.rows

    def close(self, *rows):
        return close_call(self.k, rows, self.n)

    def test_retry(self):
        for rows in itertools.permutations([self.a, self.b, self.b.copy()]):
            self.assertEqual(self.close(*rows), dict(call=self.k, status="ok",
                attempts=2, retries=1, elapsed_ms=1040, active_ms=940,
                gap_ms=100, outcomes={"timeout":1,"ok":1}))

    def test_loss(self):
        for rows in [[], [self.a], [self.b], [self.b,self.b]]:
            self.assertEqual(self.close(*rows), {"call":self.k,"status":"gap"})

    def test_conflict(self):
        for row in [dict(self.b, attempt=3), dict(self.b, call="c002"),
                    dict(self.b, end_ms=1100)]:
            with self.assertRaises(ValueError):
                self.close(self.a, self.b, row)

    def test_sequence(self):
        for x in ["ok","invalid","denied"]:
            with self.assertRaises(ValueError):
                self.close(dict(self.a,outcome=x), self.b)
        with self.assertRaises(ValueError):
            self.close(self.a,dict(self.b,start_ms=799))

    def test_projection(self):
        self.assertNotIn("PRIVATE", json.dumps([project(self.a),self.close(*self.rows)]))
        for k,v in dict(tool="PRIVATE",call="PRIVATE",outcome="PRIVATE",
                        attempt=True,start_ms=-1,end_ms=60001).items():
            with self.assertRaises(ValueError):
                project(dict(self.a,**{k:v}))

    def test_grid(self):
        for x,y,z in itertools.product(range(10),repeat=3):
            result=self.close(dict(self.a,end_ms=x),
                dict(self.b,start_ms=x+y,end_ms=x+y+z))
            self.assertEqual((result["active_ms"],result["gap_ms"],
                              result["elapsed_ms"]),(x+z,y,x+y+z))

    def test_outcomes(self):
        self.assertEqual([close_call(k,r,n)["status"] for k,n,r in samples()],
                         ["ok","ok","invalid","gap"])
