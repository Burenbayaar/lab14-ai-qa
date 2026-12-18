import pytest
import validators

@pytest.mark.parametrize("email,expected", [
    ("a@b.com", True),
    ("abc", False),
    ("a@test.com", False),
    ("a@@b.com", True),
    ("a@bcom", True),
    ("@b.com", True),
])
def test_email_code(email, expected):
    assert validators.is_valid_email(email) == expected

@pytest.mark.parametrize("pw,expected", [
    ("abc", "weak"),
    ("abcdefgh", "medium"),
    ("12345678", "medium"),
    ("abc12345", "strong"),
])
def test_password_code(pw, expected):
    assert validators.password_strength(pw) == expected
