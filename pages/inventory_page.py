"""Inventory page object for saucedemo.com."""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page object representing the Sauce Demo product inventory screen.

    All locators are defined as class-level constants so they are easy to
    update if the application markup changes.
    """

    # ------------------------------------------------------------------
    # URL
    # ------------------------------------------------------------------
    URL = "https://www.saucedemo.com/inventory.html"

    # ------------------------------------------------------------------
    # Sort option constants
    # ------------------------------------------------------------------
    SORT_AZ = "az"
    SORT_ZA = "za"
    SORT_PRICE_LOW = "lohi"
    SORT_PRICE_HIGH = "hilo"

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    PRODUCT_LIST = (By.CSS_SELECTOR, ".inventory_list")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    PRODUCT_PRICES = (By.CSS_SELECTOR, ".inventory_item_price")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, ".inventory_item button")
    SORT_DROPDOWN = (By.CSS_SELECTOR, ".product_sort_container")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def open(self) -> "InventoryPage":
        """Navigate the browser directly to the inventory page.

        Returns:
            self, to allow method chaining.
        """
        self.driver.get(self.URL)
        return self

    # ------------------------------------------------------------------
    # Page actions
    # ------------------------------------------------------------------

    def sort_by(self, option: str) -> "InventoryPage":
        """Select a sort order from the product sort dropdown.

        Args:
            option: One of the SORT_* class constants, e.g. ``SORT_AZ``.

        Returns:
            self, to allow method chaining.
        """
        dropdown_element = self.wait_for_element(self.SORT_DROPDOWN)
        Select(dropdown_element).select_by_value(option)
        return self

    def add_product_to_cart(self, product_name: str) -> "InventoryPage":
        """Click the Add-to-cart button for a product identified by its name.

        The method locates the product card that contains *product_name* and
        clicks the button inside that card, so the correct button is targeted
        even when multiple products are displayed.

        Args:
            product_name: The exact display name of the product to add.

        Returns:
            self, to allow method chaining.

        Raises:
            ValueError: If no product with *product_name* is found on the page.
        """
        # Wait for the list to be present before searching within it.
        self.find_element(self.PRODUCT_LIST)

        items = self.driver.find_elements(By.CSS_SELECTOR, ".inventory_item")
        for item in items:
            name_element = item.find_element(By.CSS_SELECTOR, ".inventory_item_name")
            if name_element.text.strip() == product_name:
                btn = item.find_element(By.CSS_SELECTOR, "button")
                self.driver.execute_script("arguments[0].click();", btn)
                return self

        raise ValueError(f"Product not found on the inventory page: {product_name!r}")

    # ------------------------------------------------------------------
    # Assertion helpers
    # ------------------------------------------------------------------

    def get_product_names(self) -> list[str]:
        """Return the display names of all products currently shown.

        Returns:
            A list of product name strings in their current display order.
        """
        self.find_element(self.PRODUCT_LIST)
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [el.text.strip() for el in elements]

    def get_product_prices(self) -> list[float]:
        """Return the prices of all products currently shown as floats.

        The leading ``$`` is stripped before conversion so the values can be
        compared numerically.

        Returns:
            A list of prices (as ``float``) in their current display order.
        """
        self.find_element(self.PRODUCT_LIST)
        elements = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [float(el.text.strip().lstrip("$")) for el in elements]

    def get_cart_count(self) -> int:
        """Return the number shown on the shopping-cart badge.

        Returns:
            The integer cart item count, or ``0`` if the badge is not visible.
        """
        try:
            badge = self.wait_for_element(self.CART_BADGE, timeout=5)
            return int(badge.text.strip())
        except Exception:
            return 0
