from decimal import Decimal

from quant_platform.core.exceptions import DataValidationError


def validate_positive_price(value: Decimal | int | float, field_name: str = "price") -> Decimal:
    """Return a Decimal price or raise a domain validation error."""
    try:
        result = Decimal(str(value))
    except Exception as exc:
        raise DataValidationError(f"{field_name} must be numeric") from exc

    if not result.is_finite() or result <= 0:
        raise DataValidationError(f"{field_name} must be a finite value greater than zero")
    return result


def validate_lot_quantity(quantity: int, lot_size: int) -> None:
    if lot_size <= 0:
        raise DataValidationError("lot_size must be greater than zero")
    if quantity <= 0 or quantity % lot_size != 0:
        raise DataValidationError("quantity must be positive and a whole multiple of lot_size")
