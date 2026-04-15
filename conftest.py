"""Pytest configuration and shared fixtures for the QA Automation Framework.

Selenium 4 ships with selenium-manager, which automatically downloads and
manages the correct ChromeDriver binary — no manual installation required.
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def _build_chrome_options() -> Options:
    """Return a configured ChromeOptions object for headless testing."""
    options = Options()
    options.add_argument("--headless=new")       # modern headless mode (Chrome 112+)
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    return options


@pytest.fixture()
def driver():
    """Provide a headless Chrome WebDriver instance for a single test.

    The browser is created before the test runs and is automatically quit
    afterwards, even if the test raises an exception.

    Yields:
        selenium.webdriver.Chrome: A ready-to-use WebDriver instance.
    """
    chrome_driver = webdriver.Chrome(options=_build_chrome_options())
    chrome_driver.implicitly_wait(0)  # rely on explicit waits in BasePage
    yield chrome_driver
    chrome_driver.quit()
