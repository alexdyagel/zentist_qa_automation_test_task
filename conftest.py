import os

import pytest
from playwright.sync_api import sync_playwright

from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.secure_page import SecurePage


def pytest_addoption(parser):
    """Register custom pytest command-line options for the test suite."""
    parser.addoption("--headless", action="store_true")


@pytest.fixture(scope="session")
def headless(pytestconfig):
    """Return whether the browser should run in headless mode."""
    return pytestconfig.getoption("--headless")


@pytest.fixture(scope="session")
def browser(headless):
    """Create one browser instance for the entire test session."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture
def page(browser):
    """Provide a fresh page in a new browser context for each test."""
    context = browser.new_context(base_url=os.environ["URL"])
    yield context.new_page()
    context.close()


@pytest.fixture()
def main_page(page) -> MainPage:
    """Return a page object for interactions with the main page."""
    return MainPage(page)


@pytest.fixture()
def login_page(page) -> LoginPage:
    """Return a page object for interactions with the login page."""
    return LoginPage(page)


@pytest.fixture()
def secure_page(page) -> SecurePage:
    """Return a page object for interactions with the secure page."""
    return SecurePage(page)
