import unittest
from weather import classify_wind


class WindTests(unittest.TestCase):
    def test_below(self):
        self.assertEqual(classify_wind(11.9), "NORMAL")

    def test_at_limit(self):
        self.assertEqual(classify_wind(12.0), "REVIEW")

    def test_above(self):
        self.assertEqual(classify_wind(12.1), "REVIEW")

    def test_zero(self):
        self.assertEqual(classify_wind(0), "NORMAL")

    def test_negative(self):
        self.assertEqual(classify_wind(-1), "UNKNOWN")

    def test_invalid(self):
        for value in (None, "нет данных", True, float("nan"), float("inf")):
            with self.subTest(value=value):
                self.assertEqual(classify_wind(value), "UNKNOWN")


if __name__ == "__main__":
    unittest.main()
