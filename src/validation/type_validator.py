"""Type validation."""

from .exceptions import TypeValidationError


def validate_type(value, expected_type):
    """
    Validate that value is of expected_type.

    Args:
        value: Value to validate
        expected_type: Expected Python type

    Returns:
        value if valid

    Raises:
        TypeValidationError: If value is not of expected type
    """
    if not isinstance(value, expected_type):
        actual_type = type(value).__name__
        expected_name = expected_type.__name__
        raise TypeValidationError(
            f"Expected {expected_name}, got {actual_type}"
        )
    return value


if __name__ == '__main__':
    print(validate_type("2",str))