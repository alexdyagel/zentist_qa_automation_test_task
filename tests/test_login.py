"""UI tests for login validation and authenticated flow."""

import os
import pytest

from utils import test_utils
from utils.test_utils import ExceptionsMessages


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (test_utils.get_random_string(), test_utils.get_random_string(), ExceptionsMessages.wrong_username),
        (os.environ["LOGIN"], test_utils.get_random_string(), ExceptionsMessages.wrong_password),
        ("", os.environ["PASSWORD"], ExceptionsMessages.wrong_username),
        (os.environ["LOGIN"], "", ExceptionsMessages.wrong_password),
        (os.environ["LOGIN"].upper(), os.environ["PASSWORD"], ExceptionsMessages.wrong_username),
        (' ' + os.environ["LOGIN"], os.environ["PASSWORD"], ExceptionsMessages.wrong_username),
        (os.environ["LOGIN"], os.environ["PASSWORD"].upper(), ExceptionsMessages.wrong_password)
    ]
)
def test_login_with_invalid_creds(main_page, login_page, username, password, expected_error):
    """Verify invalid credentials produce the expected error message.

    Covered cases:
    - random username with random password
    - valid username with random password
    - empty username with valid password
    - valid username with empty password
    - uppercase valid username with valid password
    - valid username with a leading space and valid password
    - valid username with uppercase valid password
    """
    main_page.open()
    main_page.go_to_login()
    login_page.login(username, password)
    assert expected_error in login_page.get_error_message(), (
        f"There should be error message '{expected_error}' for invalid credentials.")


def test_successful_login_and_logout(login_page, secure_page):
    """Verify a valid user can log in and then log out."""
    login_page.open()
    login_page.login(os.environ["LOGIN"], os.environ["PASSWORD"])
    secure_page.validate_page_is_opened()
    assert secure_page.get_title(), "Secure page title should be non-empty."
    assert secure_page.get_content(), "Secure page should have content."
    assert secure_page.logout_button_exists(), "Page should have logout button."
    secure_page.logout_button_click()
    login_page.validate_page_is_opened()
