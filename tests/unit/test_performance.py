import pytest
import time

from src.validation.type_validator import validate_type
from src.validation.email_validator import validate_email
from src.validation.password_validator import validate_password_strength
from src.validation.range_validator import validate_age,validate_discount
from src.validation.presence_validator import validate_required
from src.validation.username_validator import validate_username
from src.validation.date_validator import validate_date_range


def is_fast(func, *args, **kwargs):
    start = time.perf_counter()
    func(*args, **kwargs)
    return time.perf_counter() - start


@pytest.mark.parametrize(
    "func,args",
    [
        (validate_type, (2,int)),
        (validate_email, ("m@gmail.com",)),
        (validate_password_strength, ("Azertyuiop@1",)),
        (validate_age, (15,)),
        (validate_discount,(0.3,)),
        (validate_required,([1,2],"name")),
        (validate_username,("name",)),
        (validate_date_range,("2020-5-12","2022-6-7"))
    ],)



def test_time_benchmarking(func,args):
    assert is_fast(func,*args) < 0.001


    

@pytest.mark.parametrize(
    "func,args",
    [
        (validate_type, (2,int)),
        (validate_email, ("m@gmail.com",)),
        (validate_password_strength, ("Azertyuiop@1",)),
        (validate_age, (15,)),
        (validate_discount,(0.3,)),
        (validate_required,([1,2],"name")),
        (validate_username,("name",)),
        (validate_date_range,("2020-5-12","2022-6-7"))
    ],)

def test_load(func,args):
    start = time.perf_counter()
    for _ in range(100):
        func(*args)
    duration_1 = time.perf_counter() - start

    start = time.perf_counter()
    for _ in range(100):
        func(*args)
    duration_2 = time.perf_counter() - start

    assert duration_1/duration_2 < 2


