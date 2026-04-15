"""Temporary debug script — inspects the cart page DOM after adding a product."""

import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def build_options() -> Options:
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-gpu")
    return options


driver = webdriver.Chrome(options=build_options())
wait = WebDriverWait(driver, 10)

try:
    # 1. Login
    driver.get("https://www.saucedemo.com")
    wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".inventory_list")))

    # 2. Add Sauce Labs Backpack (first add-to-cart button)
    add_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".inventory_item button")))
    add_btn.click()

    # 3. Click cart icon
    driver.find_element(By.CSS_SELECTOR, ".shopping_cart_link").click()

    # 4. Wait for page to settle
    time.sleep(3)

    # 5. Print URL and title
    print("=== URL ===")
    print(driver.current_url)
    print("\n=== TITLE ===")
    print(driver.title)

    # 6. Print all buttons with id, text, data-test
    print("\n=== BUTTONS ===")
    buttons = driver.find_elements(By.TAG_NAME, "button")
    for btn in buttons:
        bid = btn.get_attribute("id")
        btext = btn.text.strip()
        bdata = btn.get_attribute("data-test")
        print(f"  id={bid!r:30s}  text={btext!r:30s}  data-test={bdata!r}")

    # 7. Full page source
    print("\n=== PAGE SOURCE ===")
    print(driver.page_source)

finally:
    driver.quit()
