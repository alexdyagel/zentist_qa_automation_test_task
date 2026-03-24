"""Base page object with common navigation and assertions."""
import os

from playwright.sync_api import Page, expect


class BasePage:
    """Store shared selectors and helper methods for page objects."""

    FORK_ME = 'img[alt="Fork me on GitHub"]'

    def __init__(self, page: Page, path: str, page_name: str):
        """Initialize a base page object with routing metadata."""
        self.page = page
        self.path = path
        self.page_name = page_name

    def get_title(self) -> str:
        """Return the current page title."""
        return self.page.title()

    def has_fork_me_link(self) -> bool:
        """Check whether the GitHub ribbon is visible."""
        return self.page.locator(self.FORK_ME).is_visible()

    def get_content(self) -> str:
        """Return the full HTML content of the current page."""
        return self.page.content()

    def open(self):
        """Open the URL represented by the page object."""
        self.page.goto(self.path)

    def validate_page_is_opened(self):
        """Assert that the browser is currently opened on this page."""
        expect(self.page, f"{self.page_name} should be opened.").to_have_url(
            os.environ["URL"] + self.path)
