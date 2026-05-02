"""Email validation."""

import re

from .exceptions import FormatValidationError


EMAIL_PATTERN = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"


def validate_email(email):
    """
    Validate email format.

    Pattern: must contain @, domain, and TLD (.com, .org, etc.)

    Args:
        email: Email string to validate

    Returns:
        email if valid

    Raises:
        FormatValidationError: If email format is invalid
    """
    if not email or not re.match(EMAIL_PATTERN, email):
        raise FormatValidationError(
            f"Invalid email format: {email}"
        )
    return email
