import pytest

from src.validation.exceptions import (
    ValidationError,
    TypeValidationError,
    FormatValidationError,
    RangeValidationError,
    PresenceValidationError,
)

from src.validation.type_validator import validate_type
from src.validation.email_validator import validate_email
from src.validation.password_validator import validate_password_strength
from src.validation.range_validator import validate_age,validate_discount
from src.validation.presence_validator import validate_required
from src.validation.username_validator import validate_username
from src.validation.date_validator import validate_date_range

# ============================================
# F01 : Type validation: validate_type() checks value is correct Python type
# ============================================

@pytest.mark.parametrize("value,type",[(2,int),("Z",str),([1,2,3],list),({},dict)])
def test_validate_type(value,type):
    assert validate_type(value,type) == value

# ============================================
# F02 : Type validation: rejects None, wrong types with clear message
# ============================================

@pytest.mark.parametrize("value,type",[("2",int),("Z",list),([1,2,3],str),({},float)])
def test_none_validate_type(value,type):
    with pytest.raises(TypeValidationError):
          validate_type(value,type)

# ============================================
# F03 : Format validation: validate_email() checks valid email format
# ============================================
@pytest.mark.parametrize("email",[("meh.po@yahoo.com"),
                                  ("mehdi@gmail.com"),
                                  ("m@gm.net"),
                                  ("i@out.or")])
def test_valid_email(email):
    assert validate_email(email) == email


# ============================================
# F04 : Format validation: rejects invalid emails (missing @, no domain, etc.)
# ============================================

@pytest.mark.parametrize("email",[("@yahoo.com"),
                                  ("mehdi@gmailcom"),
                                  ("mgm.net"),
                                  ("i@out.o")])
def test_none_validate_email(email):
    with pytest.raises(FormatValidationError):
          validate_email(email)


# ============================================
# F05 : Format validation: validate_password_strength() checks uppercase, lowercase, digit, special char
# ============================================
@pytest.mark.parametrize("password",[("Azertyuiop1@"),
                                  ("Damn!2You"),
                                  ("m@gMnet1"),
                                  ("i@oUtor4")])

def test_valide_password(password):
    assert validate_password_strength(password) == password



# ============================================
# F06 : Format validation: rejects weak passwords with specific error per rule
# ============================================
@pytest.mark.parametrize("password",[("Aze"),
                                  ("azertyui1@"),
                                  ("1@AZERTYUI"),
                                  ("AZERTYUIOP@"),
                                  ("AZERTYUIOP1"),
                                  ("Mpojw")])

def test_not_valide_password(password):
        with pytest.raises(FormatValidationError):
          validate_password_strength(password)



# ============================================
# F07 : Range validation: validate_age() checks 0-150 range
# ============================================
@pytest.mark.parametrize("age",[(0),(150),(25),(33)])
def test_valide_age(age):
     assert validate_age(age) == age



# ============================================
# F08 : Range validation: rejects negative age, rejects age > 150
# ============================================
@pytest.mark.parametrize("age",[(170),(200),(-25),(-33.4)])
def test_not_valide_age(age):
        with pytest.raises(RangeValidationError):
          validate_age(age)



# ============================================
# F09 : Range validation: validate_discount() checks 0.0-1.0 range
# ============================================
@pytest.mark.parametrize("discount",[(0),(1),(0.5),(0.04)])
def test_valide_discount(discount):
     assert validate_discount(discount) == discount



# ============================================
# F10 : Range validation: rejects discount < 0 or > 1
# ============================================
@pytest.mark.parametrize("discount",[(-1),(1.5),(-0.1),(4)])
def test_not_valide_discount(discount):
        with pytest.raises(RangeValidationError):
          validate_discount(discount)



# ============================================
# F11 : Presence validation: validate_required() rejects None, empty string, empty list
# ============================================
@pytest.mark.parametrize("value,field",[(0,"number"),
                                        ("hey","word"),
                                        ([25],"list"),
                                        ({"name": 5},"dict")])
def test_valide_presence(value,field):
    assert validate_required(value,field) == value




# ============================================
# F12 : Presence validation: rejects whitespace-only strings
# ============================================

@pytest.mark.parametrize("value,field",[("","number"),
                                        (None,"word"),
                                        ([],"list")])
# Comment : if i put an empty dict , it does not raise exception
def test_none_valide_presence(value,field):
        with pytest.raises(PresenceValidationError):
            validate_required(value,field)


# ============================================
# F13 : Business rule: validate_username() rejects reserved usernames (admin, root, system, guest)
# ============================================
@pytest.mark.parametrize("username",[("M@"),
                                  ("You"),
                                  ("yondaime"),
                                  ("hey")])
def test_validate_username(username):
     assert validate_username(username) == username





# ============================================
# F14 : Business rule: validate_username() is case-insensitive for reserved check
# ============================================
@pytest.mark.parametrize("username",[("ADMIN"),
                                  ("root"),
                                  ("SystEm"),
                                  ("GUEST")])

def test_not_valide_username(username):
        with pytest.raises(ValidationError):
          validate_username(username)




# ============================================
# F15 : Business rule: validate_date_range() checks start <= end
# ============================================
@pytest.mark.parametrize("start,end",[("2020-10-25","2025-10-30"),
                                      ("2022-02-25","2027-11-30"),
                                      ("1997-10-25","2055-05-02"),
                                      ("202-10-25","202-10-25")])
def test_validate_date(start,end):
     assert validate_date_range(start,end) == (start,end)


# ============================================
# F16 : Business rule: rejects start > end with clear message
# ============================================
@pytest.mark.parametrize("start,end",[("2029-10-25","2025-10-30"),
                                      ("2022-12-25","2022-11-29"),
                                      ("1997-10-25","1997-10-21")])
def test_not_validate_date(start,end):
        with pytest.raises(ValidationError):
          validate_date_range(start,end)