import unittest

from calculator import calculate_annual_price


class TestCalculateAnnualPrice(unittest.TestCase):
    def test_annual_discount(self):
        # $10/month = $120/year; with the intended 20% discount, annual price = $96
        self.assertEqual(calculate_annual_price(10), 96)

    def test_zero_dollar_subscription(self):
        self.assertEqual(calculate_annual_price(0), 0)


if __name__ == "__main__":
    unittest.main()
