from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

options = Options()
options.add_argument("--headless=new")
options.add_argument("--window-size=1920,1080")
driver = webdriver.Chrome(options=options)

driver.get("https://www.saucedemo.com")
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.execute_script("arguments[0].click();", driver.find_element(By.ID, "login-button"))
time.sleep(2)

btn = driver.find_elements(By.CSS_SELECTOR, ".inventory_item button")[0]
driver.execute_script("arguments[0].click();", btn)
time.sleep(1)

driver.get("https://www.saucedemo.com/cart.html")
time.sleep(1)
driver.execute_script("arguments[0].click();", driver.find_element(By.ID, "checkout"))
time.sleep(2)
print("Step one URL:", driver.current_url)

set_react_value = """
    var el = arguments[0];
    var value = arguments[1];
    var nativeInputValueSetter = Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype, 'value').set;
    nativeInputValueSetter.call(el, value);
    el.dispatchEvent(new Event('input', {bubbles: true}));
"""

for field_id, value in [("first-name", "John"), ("last-name", "Doe"), ("postal-code", "12345")]:
    el = driver.find_element(By.ID, field_id)
    driver.execute_script(set_react_value, el, value)

print("Fields populated — first-name:", driver.find_element(By.ID, "first-name").get_attribute("value"))

# Try React setter + JS .click() on the button (not Selenium click)
continue_btn = driver.find_element(By.ID, "continue")
driver.execute_script("arguments[0].click();", continue_btn)
time.sleep(2)
print("URL after JS click on continue:", driver.current_url)

driver.quit()
