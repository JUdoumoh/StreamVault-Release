import unittest

from calculator import calculate_annual_price


class TestCalculateAnnualPrice(unittest.TestCase):
    def test_annual_discount(self):
        # $10/month = $120/year; with the intended 20% discount, annual price = $96
        self.assertEqual(calculate_annual_price(10), 96)

    def test_zero_dollar_subscription(self):
        self.assertEqual(calculate_annual_price(0), 0)

    def test_annual_discount_25_dollars(self):
        self.assertEqual(
            calculate_annual_price(25),
            240.0
        )

    # Why $240? Because $25 X 12 = $300. $300 X 20% = 60% discount. $300 - $60 = $240


if __name__ == "__main__":
    unittest.main()
