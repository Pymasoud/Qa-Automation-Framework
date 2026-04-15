"""Test suite for the Sauce Demo login page.

Covers:
- Successful login with valid credentials.
- Failed login with an incorrect password.
- Failed login with a locked-out account.
"""

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.login_page import LoginPage


# ---------------------------------------------------------------------------
# Test data constants
# ---------------------------------------------------------------------------

VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"
WRONG_PASSWORD = "wrong_password"
LOCKED_USERNAME = "locked_out_user"

INVENTORY_PATH = "/inventory.html"
WRONG_CREDENTIALS_ERROR = "Epic sadface: Username and password do not match any user in this service"
LOCKED_USER_ERROR = "Epic sadface: Sorry, this user has been locked out."


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


class TestLogin:
    """Login-page test cases for saucedemo.com."""

    def test_successful_login_redirects_to_inventory(self, driver: WebDriver) -> None:
        """A valid username and password should land the user on /inventory.html.

        Steps:
            1. Open the login page.
            2. Enter valid credentials.
            3. Click the Login button.
            4. Assert the URL ends with /inventory.html.
        """
        login_page = LoginPage(driver)
        login_page.open().login(VALID_USERNAME, VALID_PASSWORD)

        assert driver.current_url.endswith(INVENTORY_PATH), (
            f"Expected URL to end with '{INVENTORY_PATH}', got: {driver.current_url}"
        )

    def test_wrong_password_shows_error_message(self, driver: WebDriver) -> None:
        """Submitting an incorrect password should display an inline error message.

        Steps:
            1. Open the login page.
            2. Enter the valid username with a wrong password.
            3. Click the Login button.
            4. Assert the error banner contains the expected message.
        """
        login_page = LoginPage(driver)
        login_page.open().login(VALID_USERNAME, WRONG_PASSWORD)

        assert login_page.is_error_displayed(), "Error banner should be visible after wrong password."
        assert login_page.get_error_message() == WRONG_CREDENTIALS_ERROR, (
            f"Unexpected error message: {login_page.get_error_message()!r}"
        )

    def test_locked_out_user_shows_error_message(self, driver: WebDriver) -> None:
        """A locked account should show a specific locked-out error message.

        Steps:
            1. Open the login page.
            2. Enter the locked-out username with the correct password.
            3. Click the Login button.
            4. Assert the error banner contains the locked-out message.
        """
        login_page = LoginPage(driver)
        login_page.open().login(LOCKED_USERNAME, VALID_PASSWORD)

        assert login_page.is_error_displayed(), "Error banner should be visible for a locked account."
        assert login_page.get_error_message() == LOCKED_USER_ERROR, (
            f"Unexpected error message: {login_page.get_error_message()!r}"
        )
