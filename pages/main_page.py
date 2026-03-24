"""Page object for the application home page."""
from playwright.sync_api import Page

from pages.base_page import BasePage


class MainPage(BasePage):
    """Represent the landing page and its primary navigation."""

    LOGIN_LINK = 'a[href="/login"]'
    LINK = '#content ul li a'

    def __init__(self, page: Page):
        """Initialize the main page object."""
        super().__init__(page, path="/", page_name='main page')

    def count_links(self) -> int:
        """Count demo links displayed on the main page."""
        return self.page.locator(self.LINK).count()

    def go_to_login(self):
        """Navigate from the main page to the login page."""
        self.page.click(self.LOGIN_LINK)
