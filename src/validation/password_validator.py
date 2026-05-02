"""Password strength validation."""

from .exceptions import FormatValidationError


def validate_password_strength(password):
    """
    Validate password strength.

    Requirements:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character (!@#$%^&*)

    Args:
        password: Password string to validate

    Returns:
        password if valid

    Raises:
        FormatValidationError: If password does not meet requirements
    """
    if not password or len(password) < 8:
        raise FormatValidationError(
            "Password must be at least 8 characters"
        )

    if not any(c.isupper() for c in password):
        raise FormatValidationError(
            "Password must contain at least one uppercase letter"
        )

    if not any(c.islower() for c in password):
        raise FormatValidationError(
            "Password must contain at least one lowercase letter"
        )

    if not any(c.isdigit() for c in password):
        raise FormatValidationError(
            "Password must contain at least one digit"
        )

    if not any(c in "!@#$%^&*" for c in password):
        raise FormatValidationError(
            "Password must contain at least one special character (!@#$%^&*)"
        )

    return password
