"""Range validation for numeric values."""

from .exceptions import RangeValidationError


def validate_age(age):
    """
    Validate age is within 0-150 range.

    Args:
        age: Age in years (int)

    Returns:
        age if valid

    Raises:
        RangeValidationError: If age is outside 0-150 range
    """
    if age < 0 or age > 150:
        raise RangeValidationError(
            f"Age must be between 0 and 150, got {age}"
        )
    return age


def validate_discount(discount):
    """
    Validate discount is within 0.0-1.0 range.

    Args:
        discount: Discount as decimal (0.0-1.0)

    Returns:
        discount if valid

    Raises:
        RangeValidationError: If discount is outside 0.0-1.0 range
    """
    if discount < 0.0 or discount > 1.0:
        raise RangeValidationError(
            f"Discount must be between 0.0 and 1.0, got {discount}"
        )
    return discount
