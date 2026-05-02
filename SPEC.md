# Data Validation — Specification

## Requirements

| ID  | Requirement |
|-----|-------------|
| F01 | Type validation: validate_type() checks value is correct Python type |
| F02 | Type validation: rejects None, wrong types with clear message |
| F03 | Format validation: validate_email() checks valid email format |
| F04 | Format validation: rejects invalid emails (missing @, no domain, etc.) |
| F05 | Format validation: validate_password_strength() checks uppercase, lowercase, digit, special char |
| F06 | Format validation: rejects weak passwords with specific error per rule |
| F07 | Range validation: validate_age() checks 0-150 range |
| F08 | Range validation: rejects negative age, rejects age > 150 |
| F09 | Range validation: validate_discount() checks 0.0-1.0 range |
| F10 | Range validation: rejects discount < 0 or > 1 |
| F11 | Presence validation: validate_required() rejects None, empty string, empty list |
| F12 | Presence validation: rejects whitespace-only strings |
| F13 | Business rule: validate_username() rejects reserved usernames (admin, root, system, guest) |
| F14 | Business rule: validate_username() is case-insensitive for reserved check |
| F15 | Business rule: validate_date_range() checks start <= end |
| F16 | Business rule: rejects start > end with clear message |
| P01 | Each validation function completes in < 1ms |
| P02 | Validation does not slow down with batch operations (100+ validations) |

## Components

- `TypeValidator` — validate_type(value, expected_type)
- `EmailValidator` — validate_email(email)
- `PasswordValidator` — validate_password_strength(password)
- `RangeValidator` — validate_age(age), validate_discount(discount)
- `PresenceValidator` — validate_required(value, field_name)
- `UsernameValidator` — validate_username(username)
- `DateValidator` — validate_date_range(start, end)

---

## Behavior

### Exceptions (define these first)

```
ValidationError   — base exception for all validation failures
TypeValidationError < ValidationError
FormatValidationError < ValidationError
RangeValidationError < ValidationError
PresenceValidationError < ValidationError
```

---

### TypeValidator

```python
def validate_type(value, expected_type):
    """
    Raises TypeValidationError if value is not expected_type.
    Returns value if valid.
    """
    # E.g., validate_type(25, int) → 25
    # E.g., validate_type("25", int) → raises TypeValidationError("Expected int, got str")
```

---

### EmailValidator

```python
def validate_email(email):
    """
    Validates email format: must contain @, must have domain and TLD.
    Raises FormatValidationError if invalid.
    Returns email if valid.
    
    Pattern: ^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$
    """
    # E.g., validate_email("john@example.com") → "john@example.com"
    # E.g., validate_email("johnexample.com") → raises FormatValidationError("...")
```

---

### PasswordValidator

```python
def validate_password_strength(password):
    """
    Password must be >= 8 chars and contain:
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character from !@#$%^&*
    
    Raises FormatValidationError with specific missing rule.
    Returns password if valid.
    """
    # E.g., validate_password_strength("Abc123!@") → "Abc123!@"
    # E.g., validate_password_strength("abc123!@") → raises FormatValidationError("must contain uppercase")
```

---

### RangeValidator

```python
def validate_age(age):
    """
    Age must be int between 0 and 150 (inclusive).
    Raises RangeValidationError if out of range.
    Returns age if valid.
    """
    # E.g., validate_age(25) → 25
    # E.g., validate_age(-1) → raises RangeValidationError("...")

def validate_discount(discount):
    """
    Discount must be float between 0.0 and 1.0 (inclusive).
    Raises RangeValidationError if out of range.
    Returns discount if valid.
    """
    # E.g., validate_discount(0.5) → 0.5
    # E.g., validate_discount(1.5) → raises RangeValidationError("...")
```

---

### PresenceValidator

```python
def validate_required(value, field_name):
    """
    Value must not be None, empty string, or empty list.
    Whitespace-only strings are treated as empty.
    
    Raises PresenceValidationError if missing.
    Returns value (stripped if string) if valid.
    """
    # E.g., validate_required("john", "username") → "john"
    # E.g., validate_required("", "username") → raises PresenceValidationError("...")
    # E.g., validate_required("  ", "username") → raises PresenceValidationError("...")
```

---

### UsernameValidator

```python
RESERVED_USERNAMES = {"admin", "root", "system", "guest"}

def validate_username(username):
    """
    Username must not be a reserved name (case-insensitive).
    Raises ValidationError if reserved.
    Returns username if valid.
    """
    # E.g., validate_username("john") → "john"
    # E.g., validate_username("admin") → raises ValidationError("Username is reserved")
    # E.g., validate_username("ADMIN") → raises ValidationError("Username is reserved")
```

---

### DateValidator

```python
from datetime import date

def validate_date_range(start, end):
    """
    Start date must be <= end date.
    Both must be date objects.
    
    Raises ValidationError if start > end.
    Returns (start, end) tuple if valid.
    """
    # E.g., validate_date_range(date(2026, 1, 1), date(2026, 12, 31)) → (start, end)
    # E.g., validate_date_range(date(2026, 12, 31), date(2026, 1, 1)) → raises ValidationError("...")
```

---

## Test Structure

**Unit tests per validator:** Test each validator independently

- `test_type_validator.py` — 5-6 tests (valid, None, wrong type, etc.)
- `test_email_validator.py` — 8-10 tests (valid, missing @, missing domain, no TLD, etc.)
- `test_password_validator.py` — 8-10 tests (valid, missing uppercase, lowercase, digit, special char)
- `test_range_validator.py` — 10-12 tests (age and discount: valid, below min, above max, boundary)
- `test_presence_validator.py` — 6-8 tests (valid, None, empty string, empty list, whitespace)
- `test_username_validator.py` — 6-8 tests (valid, reserved, case-insensitive reserved)
- `test_date_validator.py` — 6-8 tests (valid, start > end, same date)

**Unit total: 50-56 tests**

**Integration tests:** Test UserRegistrationValidator (combines all validators)

- `test_user_registration.py` — 8-10 tests
  - Valid registration (all fields pass)
  - Invalid email (triggers email validation error)
  - Weak password (triggers password validation error)
  - Age out of range (triggers range validation error)
  - Missing required field (triggers presence validation error)
  - Reserved username (triggers username validation error)
  - Date range validation (start > end)
  - Multiple errors in one registration
  - Full happy path with all validators passing

**Total: 60-70 tests, 80%+ coverage**

---

## Success Criteria

- ✅ All 7 validators implemented
- ✅ UserRegistrationValidator component for integration
- ✅ 50+ unit tests, all passing
- ✅ 8-10 integration tests, all passing
- ✅ 80%+ code coverage
- ✅ Clear error messages (specific about what's wrong)
- ✅ Exceptions inherit from ValidationError base
- ✅ Performance: validation < 1ms per call
- ✅ 6+ meaningful commits
