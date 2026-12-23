"""StreamVault subscription pricing calculator."""


def calculate_annual_price(monthly_price):
    """Return the annual subscription price with the annual discount applied."""
    annual_discount_rate = 0.20  # FIXED: intended discount is 20% (0.20)
    return monthly_price * 12 * (1 - annual_discount_rate)


if __name__ == "__main__":
    print(f"Example: $10/month -> ${calculate_annual_price(10):.2f}/year")
