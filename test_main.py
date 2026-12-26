import unittest
from main import analyze


class Tests(unittest.TestCase):
    def test_rise(self):
        self.assertEqual(analyze("second,retention\n0,90\n1,110"), [])

    def test_fall(self):
        self.assertEqual(analyze("second,retention\n0,100\n1,85")[0]["loss_pp"], 15)

    def test_bad(self):
        self.assertRaises(ValueError, analyze, "second,retention\n0,1\n0,2")
