"""Helpers used by UI tests."""

import secrets
import string


def get_random_string(length: int = 10):
    """Generate a random lowercase string of the requested length."""
    return ''.join(secrets.choice(string.ascii_lowercase) for _ in range(length))


class ExceptionsMessages:
    """Store expected UI error messages used in tests."""

    wrong_password = "Your password is invalid"
    wrong_username = "Your username is invalid"
