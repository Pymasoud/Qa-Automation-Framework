"""Test suite for the Sauce Demo inventory page.

Covers:
- Products are visible after a successful login.
- Sorting products A-Z produces correct alphabetical order.
- Sorting products by price low-to-high produces ascending order.
- Adding a product to the cart increments the cart badge to "1".
"""

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


# ---------------------------------------------------------------------------
# Test data constants
# ---------------------------------------------------------------------------

VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"

EXPECTED_MIN_PRODUCT_COUNT = 6
PRODUCT_TO_ADD = "Sauce Labs Backpack"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _login_and_open_inventory(driver: WebDriver) -> InventoryPage:
    """Log in with valid credentials and return an InventoryPage instance.

    Args:
        driver: The active WebDriver session provided by the fixture.

    Returns:
        An InventoryPage ready for interaction.
    """
    LoginPage(driver).open().login(VALID_USERNAME, VALID_PASSWORD)
    return InventoryPage(driver)


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


class TestInventory:
    """Inventory-page test cases for saucedemo.com."""

    def test_products_are_displayed_after_login(self, driver: WebDriver) -> None:
        """At least six products should be visible on the inventory page after login.

        Steps:
            1. Log in with valid credentials.
            2. Retrieve all displayed product names.
            3. Assert at least six products are shown.
        """
        inventory_page = _login_and_open_inventory(driver)

        product_names = inventory_page.get_product_names()

        assert len(product_names) >= EXPECTED_MIN_PRODUCT_COUNT, (
            f"Expected at least {EXPECTED_MIN_PRODUCT_COUNT} products, "
            f"but found {len(product_names)}: {product_names}"
        )

    def test_sort_products_az(self, driver: WebDriver) -> None:
        """Sorting A-Z should make the first product name come before the last alphabetically.

        Steps:
            1. Log in with valid credentials.
            2. Sort the product list A-Z.
            3. Assert that names[0] < names[-1] (case-insensitive).
        """
        inventory_page = _login_and_open_inventory(driver)
        inventory_page.sort_by(InventoryPage.SORT_AZ)

        names = inventory_page.get_product_names()

        assert len(names) >= 2, "Need at least two products to verify sort order."
        assert names[0].lower() <= names[-1].lower(), (
            f"Products are not sorted A-Z: first={names[0]!r}, last={names[-1]!r}"
        )

    def test_sort_products_by_price_low_to_high(self, driver: WebDriver) -> None:
        """Sorting by price low-to-high should produce a non-decreasing price sequence.

        Steps:
            1. Log in with valid credentials.
            2. Sort the product list by price low-to-high.
            3. Assert that every price is less than or equal to the one after it.
        """
        inventory_page = _login_and_open_inventory(driver)
        inventory_page.sort_by(InventoryPage.SORT_PRICE_LOW)

        prices = inventory_page.get_product_prices()

        assert len(prices) >= 2, "Need at least two products to verify price sort order."
        assert prices == sorted(prices), (
            f"Prices are not in ascending order: {prices}"
        )

    def test_add_product_to_cart_updates_badge(self, driver: WebDriver) -> None:
        """Adding one product should make the cart badge display '1'.

        Steps:
            1. Log in with valid credentials.
            2. Add a single product to the cart.
            3. Assert the cart badge shows the integer value 1.
        """
        inventory_page = _login_and_open_inventory(driver)
        inventory_page.add_product_to_cart(PRODUCT_TO_ADD)

        cart_count = inventory_page.get_cart_count()

        assert cart_count == 1, (
            f"Expected cart badge to show 1 after adding one item, got: {cart_count}"
        )
