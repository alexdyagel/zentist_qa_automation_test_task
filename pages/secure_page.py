"""Page object for the secure internal area."""
from playwright.sync_api import Page

from pages.base_page import BasePage


class SecurePage(BasePage):
    """Represent the page shown after a successful login."""

    LOGOUT_BUTTON = 'a[href="/logout"]'

    def __init__(self, page: Page):
        """Initialize the secure page object."""
        super().__init__(page, path="/secure", page_name='secure page')

    def logout_button_exists(self) -> bool:
        """Check whether the logout button is visible."""
        return self.page.locator(self.LOGOUT_BUTTON).is_visible()

    def logout_button_click(self):
        """Log the current user out."""
        self.page.click(self.LOGOUT_BUTTON)
