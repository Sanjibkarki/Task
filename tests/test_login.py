import time
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_successful_login(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)
    inventory_page.wait_for_page()
    time.sleep(2)

    assert "inventory" in driver.current_url
