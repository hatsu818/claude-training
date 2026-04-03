import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from validators import validate_email, validate_phone


def test_validate_email_valid():
    assert validate_email("user@example.com") is True
    assert validate_email("user.name+tag@domain.co.jp") is True


def test_validate_email_invalid():
    assert validate_email("not-an-email") is False
    assert validate_email("missing@domain") is False
    assert validate_email("@nodomain.com") is False


def test_validate_phone_valid():
    assert validate_phone("090-1234-5678") is True
    assert validate_phone("0312345678") is True
    assert validate_phone("03-1234-5678") is True


def test_validate_phone_invalid():
    assert validate_phone("123-456-7890") is False
    assert validate_phone("abcd-efgh-ijkl") is False
