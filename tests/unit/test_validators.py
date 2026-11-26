from decimal import Decimal

import pytest

from quant_platform.core.exceptions import DataValidationError
from quant_platform.core.validators import validate_lot_quantity, validate_positive_price


def test_positive_price_returns_decimal():
    assert validate_positive_price("123.45") == Decimal("123.45")


@pytest.mark.parametrize("value", [0, -1, "NaN", "Infinity", "not-a-price"])
def test_invalid_price_is_rejected(value):
    with pytest.raises(DataValidationError):
        validate_positive_price(value)


def test_valid_lot_quantity():
    validate_lot_quantity(quantity=50, lot_size=25)


def test_invalid_lot_quantity_is_rejected():
    with pytest.raises(DataValidationError):
        validate_lot_quantity(quantity=30, lot_size=25)
