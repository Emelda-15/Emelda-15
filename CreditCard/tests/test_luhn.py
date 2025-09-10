import pytest
from validator.validator import NumberValidator
from validator.policies import LuhnPolicy

@pytest.fixture
def validator():
    return NumberValidator([LuhnPolicy()])

def test_valid_card_number(validator):
    # This card number passes the Luhn check
    # The sum of digits ends in 0
    assert validator.is_valid("4111 1111 1111 1111") is True

def test_invalid_card_number(validator):
    # This card number fails the Luhn check
    # The sum of digits does NOT end in 0
    assert validator.is_valid("4539 1488 0343 6467") is False

def test_non_digit_input(validator):
    # Input with letters or invalid characters should fail
    assert validator.is_valid("1234-5678-9ABC") is False
