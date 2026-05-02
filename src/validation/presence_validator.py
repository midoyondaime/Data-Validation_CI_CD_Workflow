"""Presence validation for required fields."""

from .exceptions import PresenceValidationError


def validate_required(value, field_name):
    """
    Validate that a required field is present and non-empty.

    Treats None, empty string, empty list, and whitespace-only strings as missing.

    Args:
        value: Value to validate
        field_name: Name of the field (for error message)

    Returns:
        value (stripped if string) if valid

    Raises:
        PresenceValidationError: If value is missing or empty
    """
    if value is None:
        raise PresenceValidationError(f"{field_name} is required")

    if isinstance(value, str):
        if not value or not value.strip():
            raise PresenceValidationError(f"{field_name} is required")
        return value.strip()

    if isinstance(value, list):
        if len(value) == 0:
            raise PresenceValidationError(f"{field_name} is required")
        return value

    return value
