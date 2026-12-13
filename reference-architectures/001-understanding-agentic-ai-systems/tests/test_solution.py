import unittest
from evaluations.solution import experiment


class Extension(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(experiment(2), (4, 0, 15))
        self.assertEqual(experiment(3), (6, 0, 18))
