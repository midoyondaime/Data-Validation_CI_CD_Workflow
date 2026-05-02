"""Username validation with reserved name checks."""

from .exceptions import ValidationError


RESERVED_USERNAMES = {"admin", "root", "system", "guest"}


def validate_username(username):
    """
    Validate username is not a reserved name.

    Reserved names checked case-insensitively.

    Args:
        username: Username string to validate

    Returns:
        username if valid

    Raises:
        ValidationError: If username is reserved
    """
    if username.lower() in RESERVED_USERNAMES:
        raise ValidationError(
            f"Username '{username}' is reserved"
        )
    return username
