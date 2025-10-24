"""
Unit Tests for User Validation Module
"""

import pytest
from user_validation import UserValidation


# -------- EMAIL TESTS --------

def test_valid_email_returns_true():
    email = "ahmed.tarek99@gmail.com"
    result = UserValidation.validate_email(email)
    assert result is True, "Valid email should return True"


def test_email_without_at_symbol_returns_false():
    email = "ahmedgmail.com"
    result = UserValidation.validate_email(email)
    assert result is False, "Email without @ symbol should return False"


def test_email_without_domain_returns_false():
    email = "ahmed@"
    result = UserValidation.validate_email(email)
    assert result is False, "Email without domain should return False"


def test_email_with_short_tld_returns_false():
    email = "ahmed@mail.c"
    result = UserValidation.validate_email(email)
    assert result is False, "Email with single-letter TLD should return False"


def test_email_with_subdomain_returns_true():
    email = "user@it.company.org"
    result = UserValidation.validate_email(email)
    assert result is True, "Email with subdomain should return True"


def test_email_with_special_chars_in_local_part_returns_true():
    email = "omar.fathy_2025@mail.net"
    result = UserValidation.validate_email(email)
    assert result is True, "Email with valid special characters should return True"


def test_email_with_uppercase_returns_true():
    email = "OMAR@GMAIL.COM"
    result = UserValidation.validate_email(email)
    assert result is True, "Uppercase email should return True (case-insensitive)"


def test_email_with_space_returns_false():
    email = "ali hassan@mail.com"
    result = UserValidation.validate_email(email)
    assert result is False, "Email with spaces should return False"


def test_empty_email_returns_false():
    email = ""
    result = UserValidation.validate_email(email)
    assert result is False, "Empty email should return False"


def test_none_email_returns_false():
    email = None
    result = UserValidation.validate_email(email)
    assert result is False, "None email should return False"


# -------- USERNAME TESTS --------

def test_valid_username_returns_true():
    username = "karim_ahmed22"
    result = UserValidation.validate_username(username)
    assert result is True, "Valid username should return True"


def test_username_too_short_returns_false():
    username = "xy"
    result = UserValidation.validate_username(username)
    assert result is False, "Username with less than 3 characters should return False"


def test_username_too_long_returns_false():
    username = "this_is_an_extremely_long_username_2025"
    result = UserValidation.validate_username(username)
    assert result is False, "Username longer than 20 characters should return False"


def test_username_with_special_chars_returns_false():
    username = "ahmed#user"
    result = UserValidation.validate_username(username)
    assert result is False, "Username with special characters should return False"


def test_username_with_space_returns_false():
    username = "user name"
    result = UserValidation.validate_username(username)
    assert result is False, "Username with spaces should return False"


def test_username_exactly_3_chars_returns_true():
    username = "xyz"
    result = UserValidation.validate_username(username)
    assert result is True, "Username with exactly 3 characters should return True"


def test_empty_username_returns_false():
    username = ""
    result = UserValidation.validate_username(username)
    assert result is False, "Empty username should return False"


def test_none_username_returns_false():
    username = None
    result = UserValidation.validate_username(username)
    assert result is False, "None username should return False"


# -------- PHONE TESTS --------

def test_valid_phone_starting_with_010_returns_true():
    phone = "01098765432"
    result = UserValidation.validate_phone_number(phone)
    assert result is True, "Valid phone starting with 010 should return True"


def test_valid_phone_starting_with_011_returns_true():
    phone = "01176543210"
    result = UserValidation.validate_phone_number(phone)
    assert result is True, "Valid phone starting with 011 should return True"


def test_valid_phone_starting_with_012_returns_true():
    phone = "01265432109"
    result = UserValidation.validate_phone_number(phone)
    assert result is True, "Valid phone starting with 012 should return True"


def test_valid_phone_starting_with_015_returns_true():
    phone = "01587654321"
    result = UserValidation.validate_phone_number(phone)
    assert result is True, "Valid phone starting with 015 should return True"


def test_valid_phone_with_country_code_20_returns_true():
    phone = "201198765432"
    result = UserValidation.validate_phone_number(phone)
    assert result is True, "Valid phone with country code 20 should return True"


def test_phone_starting_with_013_returns_false():
    phone = "01355566677"
    result = UserValidation.validate_phone_number(phone)
    assert result is False, "Phone starting with 013 should return False"


def test_phone_with_10_digits_returns_false():
    phone = "0109876543"
    result = UserValidation.validate_phone_number(phone)
    assert result is False, "Phone with 10 digits should return False"


def test_phone_with_12_digits_returns_false():
    phone = "011223344556"
    result = UserValidation.validate_phone_number(phone)
    assert result is False, "Phone with 12 digits and wrong prefix should return False"


def test_phone_with_letters_returns_false():
    phone = "01234abcd56"
    result = UserValidation.validate_phone_number(phone)
    assert result is False, "Phone with letters should return False"


def test_phone_with_spaces_returns_false():
    phone = "010 5555 6666"
    result = UserValidation.validate_phone_number(phone)
    assert result is False, "Phone with spaces should return False"


def test_empty_phone_returns_false():
    phone = ""
    result = UserValidation.validate_phone_number(phone)
    assert result is False, "Empty phone should return False"


def test_none_phone_returns_false():
    phone = None
    result = UserValidation.validate_phone_number(phone)
    assert result is False, "None phone should return False"


# -------- NATIONAL ID TESTS --------

def test_valid_national_id_century_2_returns_true():
    national_id = "29005071234567"
    result = UserValidation.validate_national_id(national_id)
    assert result is True, "Valid national ID with century 2 should return True"


def test_valid_national_id_century_3_returns_true():
    national_id = "30112151234567"
    result = UserValidation.validate_national_id(national_id)
    assert result is True, "Valid national ID with century 3 should return True"


def test_national_id_with_invalid_century_returns_false():
    national_id = "19007111234567"
    result = UserValidation.validate_national_id(national_id)
    assert result is False, "National ID with century 1 should return False"


def test_national_id_with_invalid_month_returns_false():
    national_id = "29013091234567"
    result = UserValidation.validate_national_id(national_id)
    assert result is False, "National ID with month 13 should return False"


def test_national_id_with_month_00_returns_false():
    national_id = "29000091234567"
    result = UserValidation.validate_national_id(national_id)
    assert result is False, "National ID with month 00 should return False"


def test_national_id_with_invalid_day_returns_false():
    national_id = "29001331234567"
    result = UserValidation.validate_national_id(national_id)
    assert result is False, "National ID with day 33 should return False"


def test_national_id_with_day_00_returns_false():
    national_id = "29001001234567"
    result = UserValidation.validate_national_id(national_id)
    assert result is False, "National ID with day 00 should return False"


def test_national_id_with_invalid_governorate_returns_false():
    national_id = "29001018987654"
    result = UserValidation.validate_national_id(national_id)
    assert result is False, "National ID with invalid governorate code should return False"


def test_national_id_with_13_digits_returns_false():
    national_id = "2900101123456"
    result = UserValidation.validate_national_id(national_id)
    assert result is False, "National ID with 13 digits should return False"


def test_none_national_id_returns_false():
    national_id = None
    result = UserValidation.validate_national_id(national_id)
    assert result is False, "None national ID should return False"
