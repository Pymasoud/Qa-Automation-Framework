"""Login page object for saucedemo.com."""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object representing the Sauce Demo login screen.

    All locators are defined as class-level constants so they are easy to
    update if the application markup changes.
    """

    # ------------------------------------------------------------------
    # URL
    # ------------------------------------------------------------------
    URL = "https://www.saucedemo.com/"

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def open(self) -> "LoginPage":
        """Navigate the browser to the login page.

        Returns:
            self, to allow method chaining.
        """
        self.driver.get(self.URL)
        return self

    # ------------------------------------------------------------------
    # Page actions
    # ------------------------------------------------------------------

    def enter_username(self, username: str) -> "LoginPage":
        """Type a username into the username field.

        Args:
            username: The username string to enter.

        Returns:
            self, to allow method chaining.
        """
        self.type_text(self.USERNAME_INPUT, username)
        return self

    def enter_password(self, password: str) -> "LoginPage":
        """Type a password into the password field.

        Args:
            password: The password string to enter.

        Returns:
            self, to allow method chaining.
        """
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    def click_login(self) -> "LoginPage":
        """Click the Login button.

        Returns:
            self, to allow method chaining.
        """
        self.click(self.LOGIN_BUTTON)
        return self

    def login(self, username: str, password: str) -> "LoginPage":
        """Convenience method: enter credentials and submit the form.

        Args:
            username: Account username.
            password: Account password.

        Returns:
            self, to allow method chaining.
        """
        return self.enter_username(username).enter_password(password).click_login()

    # ------------------------------------------------------------------
    # Assertions helpers
    # ------------------------------------------------------------------

    def get_error_message(self) -> str:
        """Return the text of the login error banner.

        Returns:
            The error message string displayed after a failed login attempt.
        """
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        """Check whether the error message element is currently visible.

        Returns:
            True if the error banner is present and visible, False otherwise.
        """
        try:
            self.wait_for_element(self.ERROR_MESSAGE, timeout=5)
            return True
        except Exception:
            return False
