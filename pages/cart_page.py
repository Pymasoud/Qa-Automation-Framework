"""Cart page object for saucedemo.com."""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from pages.base_page import BasePage


class CartPage(BasePage):
    """Page object representing the Sauce Demo shopping cart screen.

    All locators are defined as class-level constants so they are easy to
    update if the application markup changes.
    """

    # ------------------------------------------------------------------
    # URL
    # ------------------------------------------------------------------
    URL = "https://www.saucedemo.com/cart.html"

    # ------------------------------------------------------------------
    # Locators
    # ------------------------------------------------------------------
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def open(self) -> "CartPage":
        """Navigate the browser directly to the cart page.

        Returns:
            self, to allow method chaining.
        """
        self.driver.get(self.URL)
        return self

    # ------------------------------------------------------------------
    # Page actions
    # ------------------------------------------------------------------

    def click_checkout(self) -> "CartPage":
        """Click the Checkout button to proceed to the checkout flow.

        Returns:
            self, to allow method chaining.
        """
        btn = self.driver.find_element(*self.CHECKOUT_BUTTON)
        self.driver.execute_script("arguments[0].click();", btn)
        return self

    def click_continue_shopping(self) -> "CartPage":
        """Click the Continue Shopping button to return to the inventory page.

        Returns:
            self, to allow method chaining.
        """
        self.click(self.CONTINUE_SHOPPING_BUTTON)
        return self

    # ------------------------------------------------------------------
    # Assertion helpers
    # ------------------------------------------------------------------

    def get_cart_items(self) -> list:
        """Return all cart item WebElements currently shown in the cart.

        Returns:
            A list of WebElements for each item row, which may be empty if
            the cart contains no items.
        """
        return self.driver.find_elements(*self.CART_ITEMS)

    def get_item_names(self) -> list[str]:
        """Return the display names of all items currently in the cart.

        Returns:
            A list of item name strings in their current display order.
        """
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        return [el.text.strip() for el in elements]
