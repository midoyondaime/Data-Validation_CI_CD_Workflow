"""Validation exception hierarchy."""


class ValidationError(Exception):
    """Base exception for all validation failures."""
    pass


class TypeValidationError(ValidationError):
    """Raised when type validation fails."""
    pass


class FormatValidationError(ValidationError):
    """Raised when format validation fails."""
    pass


class RangeValidationError(ValidationError):
    """Raised when range validation fails."""
    pass


class PresenceValidationError(ValidationError):
    """Raised when presence validation fails."""
    pass
