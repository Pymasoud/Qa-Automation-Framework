"""Checkout page object for saucedemo.com.

Covers both checkout steps:
- Step one  (/checkout-step-one.html)  — customer information form.
- Step two  (/checkout-step-two.html)  — order summary and finish button.
- Confirmation (/checkout-complete.html) — order completion screen.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Page object spanning the Sauce Demo checkout flow.

    The three checkout screens share a single page object because they form
    one linear user journey and none of their locator names clash.

    All locators are defined as class-level constants so they are easy to
    update if the application markup changes.
    """

    # ------------------------------------------------------------------
    # URL (step one — entry point for the checkout flow)
    # ------------------------------------------------------------------
    URL = "https://www.saucedemo.com/checkout-step-one.html"

    # ------------------------------------------------------------------
    # Locators — step one (customer information)
    # ------------------------------------------------------------------
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    ZIP_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    # ------------------------------------------------------------------
    # Locators — step two (order overview)
    # ------------------------------------------------------------------
    FINISH_BUTTON = (By.ID, "finish")

    # ------------------------------------------------------------------
    # Locators — confirmation screen
    # ------------------------------------------------------------------
    CONFIRMATION_HEADER = (By.CSS_SELECTOR, ".complete-header")

    # ------------------------------------------------------------------
    # Page actions — step one
    # ------------------------------------------------------------------

    def fill_info(self, first: str, last: str, zip_code: str) -> "CheckoutPage":
        """Populate the customer information form on checkout step one.

        Args:
            first: Customer's first name.
            last: Customer's last name.
            zip_code: Customer's postal / ZIP code.

        Returns:
            self, to allow method chaining.
        """
        self.wait_for_element(self.FIRST_NAME_INPUT)
        _set_react_value = (
            "var nativeInputValueSetter = Object.getOwnPropertyDescriptor("
            "window.HTMLInputElement.prototype, 'value').set;"
            "nativeInputValueSetter.call(arguments[0], arguments[1]);"
            "arguments[0].dispatchEvent(new Event('input', {bubbles: true}));"
        )
        for locator, value in [
            (self.FIRST_NAME_INPUT, first),
            (self.LAST_NAME_INPUT, last),
            (self.ZIP_INPUT, zip_code),
        ]:
            el = self.driver.find_element(*locator)
            self.driver.execute_script(_set_react_value, el, value)
        return self

    def click_continue(self) -> "CheckoutPage":
        """Click the Continue button on checkout step one.

        Returns:
            self, to allow method chaining.
        """
        btn = self.find_element(self.CONTINUE_BUTTON)
        self.driver.execute_script("arguments[0].click();", btn)
        return self

    # ------------------------------------------------------------------
    # Page actions — step two
    # ------------------------------------------------------------------

    def click_finish(self) -> "CheckoutPage":
        """Click the Finish button on checkout step two to place the order.

        Returns:
            self, to allow method chaining.
        """
        btn = self.find_element(self.FINISH_BUTTON)
        self.driver.execute_script("arguments[0].click();", btn)
        return self

    # ------------------------------------------------------------------
    # Assertion helpers
    # ------------------------------------------------------------------

    def get_confirmation_header(self) -> str:
        """Return the heading text shown on the order confirmation screen.

        Returns:
            The confirmation header string, e.g. ``"Thank you for your order!"``.
        """
        return WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.CONFIRMATION_HEADER)
        ).text.strip()

    def get_error_message(self) -> str:
        """Return the text of the inline validation error on checkout step one.

        Returns:
            The error message string displayed when required fields are missing.
        """
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        """Check whether the validation error message is currently visible.

        Returns:
            True if the error banner is present and visible, False otherwise.
        """
        try:
            self.wait_for_element(self.ERROR_MESSAGE, timeout=5)
            return True
        except Exception:
            return False
