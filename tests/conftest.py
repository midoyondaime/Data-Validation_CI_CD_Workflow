import pytest
from src.validation.user_validator import UserRegistrationValidator



@pytest.fixture
def data_user():
    data = {"email": "mehdi@gmail.com","password":"Azertyui1@","age":15,"username":"mido","birth_date":"1997-10-25","end_date":"2022-10-25"}
    yield data


@pytest.fixture
def User(data_user):
    U = UserRegistrationValidator.validate(data_user)
    yield U