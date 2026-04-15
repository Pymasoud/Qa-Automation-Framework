"""Base page module providing common Selenium interactions for all page objects."""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


DEFAULT_TIMEOUT = 10


class BasePage:
    """Base class for all page objects.

    Encapsulates common Selenium actions with explicit waits so that
    individual page objects stay focused on page-specific behaviour.
    """

    def __init__(self, driver: WebDriver) -> None:
        """Initialise the base page with a WebDriver instance.

        Args:
            driver: An active Selenium WebDriver session.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)

    # ------------------------------------------------------------------
    # Core interaction helpers
    # ------------------------------------------------------------------

    def find_element(self, locator: tuple) -> WebElement:
        """Wait for an element to be present in the DOM and return it.

        Args:
            locator: A (By, value) tuple, e.g. ``(By.ID, "username")``.

        Returns:
            The located WebElement.

        Raises:
            TimeoutException: If the element is not found within the timeout.
        """
        return self.wait.until(
            EC.presence_of_element_located(locator),
            message=f"Element not found: {locator}",
        )

    def wait_for_element(self, locator: tuple, timeout: int = DEFAULT_TIMEOUT) -> WebElement:
        """Wait for an element to be visible on the page and return it.

        Unlike ``find_element``, this method waits for visibility (element
        must be rendered and not hidden), which is more appropriate for
        interactive elements.

        Args:
            locator: A (By, value) tuple.
            timeout: Maximum seconds to wait (defaults to ``DEFAULT_TIMEOUT``).

        Returns:
            The visible WebElement.

        Raises:
            TimeoutException: If the element is not visible within *timeout*.
        """
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator),
            message=f"Element not visible: {locator}",
        )

    def click(self, locator: tuple) -> None:
        """Wait for an element to be clickable, then click it.

        Args:
            locator: A (By, value) tuple identifying the target element.
        """
        element = self.wait.until(
            EC.element_to_be_clickable(locator),
            message=f"Element not clickable: {locator}",
        )
        element.click()

    def type_text(self, locator: tuple, text: str) -> None:
        """Clear an input field and type the given text into it.

        Args:
            locator: A (By, value) tuple identifying the input field.
            text: The string to type into the field.
        """
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        """Return the visible text content of an element.

        Args:
            locator: A (By, value) tuple identifying the target element.

        Returns:
            Stripped text content of the element.
        """
        return self.wait_for_element(locator).text.strip()

    def get_current_url(self) -> str:
        """Return the current URL of the browser."""
        return self.driver.current_url
