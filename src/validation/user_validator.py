"""User registration validator — orchestrates all validators."""

import datetime
from datetime import date

from .type_validator import validate_type
from .email_validator import validate_email
from .password_validator import validate_password_strength
from .range_validator import validate_age, validate_discount
from .presence_validator import validate_required
from .username_validator import validate_username
from .date_validator import validate_date_range
from .exceptions import ValidationError


class UserRegistrationValidator:
    """Validates complete user registration data using all validators."""

    def validate(user_data):
        """
        Validate user registration data.

        Expected fields in user_data:
        - email: str
        - password: str
        - age: int
        - username: str
        - birth_date: date
        - end_date: date (optional, for date range test)

        Args:
            user_data: Dict with user registration fields

        Returns:
            Validated and cleaned user_data dict

        Raises:
            ValidationError or subclasses: If any validation fails
        """
        validated = {}

        # Validate email
        email = validate_required(user_data.get("email"), "email")
        validated["email"] = validate_email(email)

        # Validate password
        password = validate_required(user_data.get("password"), "password")
        validated["password"] = validate_password_strength(password)

        # Validate age
        age = validate_required(user_data.get("age"), "age")
        age = validate_type(age, int)
        validated["age"] = validate_age(age)

        # Validate username
        username = validate_required(user_data.get("username"), "username")
        validated["username"] = validate_username(username)

        # Validate birth_date (date range: birth_date <= today)
        birth_date = validate_required(user_data.get("birth_date"), "birth_date")
        if isinstance(birth_date, str):
            birth_date = datetime.date.fromisoformat(birth_date)
        validated["birth_date"] = birth_date

        # Validate date range if end_date provided
        if "end_date" in user_data:
            end_date = user_data.get("end_date")
            if end_date:
                if isinstance(end_date, str):
                    end_date = datetime.date.fromisoformat(end_date)
                validated["birth_date"], validated["end_date"] = validate_date_range(
                    birth_date, end_date
                )
            else:
                validated["end_date"] = None

        return validated


