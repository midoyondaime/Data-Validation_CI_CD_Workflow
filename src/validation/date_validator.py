"""Date range validation."""

from datetime import date

from .exceptions import ValidationError


def validate_date_range(start, end):
    """
    Validate that start date is before or equal to end date.

    Args:
        start: Start date (date object)
        end: End date (date object)

    Returns:
        (start, end) tuple if valid

    Raises:
        ValidationError: If start > end
    """
    if start > end:
        raise ValidationError(
            f"Start date must be before or equal to end date, "
            f"got start={start}, end={end}"
        )
    return start, end
