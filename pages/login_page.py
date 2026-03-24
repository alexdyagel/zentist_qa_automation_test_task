"""Page object for the login form and its messages."""
from playwright.sync_api import expect, Page

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Represent the login page and authentication actions."""
    USERNAME = '#username'
    PASSWORD = '#password'
    LOGIN_BUTTON = 'button[type="submit"]'
    ERROR_MESSAGE = '#flash'

    def __init__(self, page: Page):
        """Initialize the login page object."""
        super().__init__(page, path="/login", page_name='login page')

    def login(self, username: str, password: str):
        """Submit the login form with the provided credentials."""
        expect(self.page.locator(self.USERNAME)).to_be_visible()
        self.page.fill(self.USERNAME, username)
        expect(self.page.locator(self.PASSWORD)).to_be_visible()
        self.page.fill(self.PASSWORD, password)
        self.page.click(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        """Return the visible login error message."""
        return self.page.locator(self.ERROR_MESSAGE).inner_text()
