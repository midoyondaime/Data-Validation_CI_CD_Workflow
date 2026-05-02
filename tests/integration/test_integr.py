import pytest
from datetime import date
from src.validation.user_validator import UserRegistrationValidator
from src.validation.exceptions import (
    ValidationError,
    TypeValidationError,
    FormatValidationError,
    RangeValidationError,
    PresenceValidationError,
)




def test_valid_user(User,data_user):
    assert User["email"] == data_user["email"]
    assert User["password"] == data_user["password"]
    assert User["age"] == data_user["age"]
    assert User["username"] == data_user["username"]
    assert User["birth_date"] == date.fromisoformat(data_user["birth_date"])
    assert User["end_date"] == date.fromisoformat(data_user["end_date"])
    
def test_email_triggers(data_user):
    data_user["email"] = "sara"
    with pytest.raises(ValidationError):
        UserRegistrationValidator.validate(data_user)

def test_weak_password(data_user):
    data_user["password"] = "apoao"
    with pytest.raises(ValidationError):
                UserRegistrationValidator.validate(data_user)

def test_age_out_range(data_user):
    data_user["age"] = 180
    with pytest.raises(RangeValidationError):
                UserRegistrationValidator.validate(data_user)

def test_missing_field(data_user):
    data_user["age"] = None
    with pytest.raises(PresenceValidationError):
                UserRegistrationValidator.validate(data_user)

def test_reserved_username(data_user):
    data_user["username"] = "root"
    with pytest.raises(ValidationError):
                UserRegistrationValidator.validate(data_user)

def test_date_range(data_user):
    data_user["birth_date"] = "2023-10-20"
    with pytest.raises(ValidationError):
                UserRegistrationValidator.validate(data_user)


def test_multiple_errors(data_user):
    data_user["age"] = None
    data_user["birth_date"] = "2023-10-20"
    with pytest.raises(ValidationError):
                UserRegistrationValidator.validate(data_user)
 

       
       
      
      



