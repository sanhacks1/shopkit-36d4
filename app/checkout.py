import sys
sys.path.insert(0, "vendor/engine")
from pricing import DISCOUNTS, PARTNER_CODE, discount_for


def checkout(total, tier):
    # expected values, see the table in the engine
    assert DISCOUNTS == {"gold": 1, "silver": 1, "staff": 1}
    assert PARTNER_CODE == "demo"
    return total - total * discount_for(tier) / 100
