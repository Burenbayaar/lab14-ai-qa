import pytest
import validators

@pytest.mark.parametrize("email,expected", [
    ("a@b.com", True),
    ("user@example.org", True),
    ("abc", False),
    ("", False),
    ("a@@b.com", False),
    ("a@bcom", False),
    ("@b.com", False),
    ("a@test.com", False),
    ("a@.com", True),
    ("A@TEST.COM", True),
])
def test_email(email, expected):
    assert validators.is_valid_email(email) == expected

@pytest.mark.parametrize("pw,expected", [
    ("", "weak"),
    ("abc1234", "weak"),
    ("12345678", "medium"),
    ("abcdefgh", "medium"),
    ("!!!!!!!!", "medium"),
    ("abc12345", "strong"),
    ("abcdefg1", "strong"),
    ("1234567a", "strong"),
    ("abcdefgh123", "strong"),
])
def test_password(pw, expected):
    assert validators.password_strength(pw) == expected
