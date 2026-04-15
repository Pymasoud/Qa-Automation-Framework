"""Test suite for the Sauce Demo checkout flow.

Covers:
- A complete purchase from login through to the confirmation screen.
- The cart correctly reflects the item that was added.
- Submitting the checkout form without filling in required fields shows an error.
"""

import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


# ---------------------------------------------------------------------------
# Test data constants
# ---------------------------------------------------------------------------

VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"

PRODUCT_BACKPACK = "Sauce Labs Backpack"
PRODUCT_BIKE_LIGHT = "Sauce Labs Bike Light"

CHECKOUT_FIRST_NAME = "John"
CHECKOUT_LAST_NAME = "Doe"
CHECKOUT_ZIP = "12345"

CONFIRMATION_TEXT = "Thank you"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _login(driver: WebDriver) -> InventoryPage:
    """Log in with valid credentials and return an InventoryPage instance.

    Args:
        driver: The active WebDriver session provided by the fixture.

    Returns:
        An InventoryPage ready for interaction.
    """
    LoginPage(driver).open().login(VALID_USERNAME, VALID_PASSWORD)
    return InventoryPage(driver)


def _go_to_cart(driver: WebDriver) -> CartPage:
    """Navigate to the cart page and return a CartPage instance.

    Args:
        driver: The active WebDriver session provided by the fixture.

    Returns:
        A CartPage ready for interaction.
    """
    driver.get("https://www.saucedemo.com/cart.html")
    return CartPage(driver)


# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------


class TestCheckout:
    """Checkout-flow test cases for saucedemo.com."""

    def test_complete_purchase_flow(self, driver: WebDriver) -> None:
        """A full end-to-end purchase should end on the order confirmation screen.

        Steps:
            1. Log in with valid credentials.
            2. Add "Sauce Labs Backpack" to the cart.
            3. Navigate to the cart page.
            4. Click Checkout.
            5. Fill in customer information and click Continue.
            6. Click Finish to place the order.
            7. Assert the confirmation header contains "Thank you".
        """
        inventory_page = _login(driver)
        inventory_page.add_product_to_cart(PRODUCT_BACKPACK)

        cart_page = _go_to_cart(driver)
        cart_page.click_checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.fill_info(
            CHECKOUT_FIRST_NAME, CHECKOUT_LAST_NAME, CHECKOUT_ZIP
        ).click_continue().click_finish()

        confirmation_header = checkout_page.get_confirmation_header()

        assert CONFIRMATION_TEXT in confirmation_header, (
            f"Expected confirmation header to contain {CONFIRMATION_TEXT!r}, "
            f"got: {confirmation_header!r}"
        )

    def test_cart_shows_correct_item(self, driver: WebDriver) -> None:
        """The cart page should display the exact product that was added.

        Steps:
            1. Log in with valid credentials.
            2. Add "Sauce Labs Bike Light" to the cart.
            3. Navigate to the cart page.
            4. Assert the item name appears in the cart's item list.
        """
        inventory_page = _login(driver)
        inventory_page.add_product_to_cart(PRODUCT_BIKE_LIGHT)

        cart_page = _go_to_cart(driver)
        item_names = cart_page.get_item_names()

        assert PRODUCT_BIKE_LIGHT in item_names, (
            f"Expected {PRODUCT_BIKE_LIGHT!r} in cart items, got: {item_names}"
        )

    def test_checkout_requires_info(self, driver: WebDriver) -> None:
        """Submitting checkout without filling in required fields should show an error.

        Steps:
            1. Log in with valid credentials.
            2. Add any product to the cart.
            3. Navigate to the cart page and click Checkout.
            4. Click Continue without filling in any customer information.
            5. Assert a validation error message is displayed.
        """
        inventory_page = _login(driver)
        inventory_page.add_product_to_cart(PRODUCT_BACKPACK)

        cart_page = _go_to_cart(driver)
        cart_page.click_checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.click_continue()

        assert checkout_page.is_error_displayed(), (
            "Expected a validation error when submitting checkout with no info filled in."
        )
