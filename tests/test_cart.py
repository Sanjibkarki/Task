import time
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
def test_add_item_to_cart(driver):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    login_page.login("standard_user", "secret_sauce")
    time.sleep(2)
    inventory_page.wait_for_page()
    time.sleep(2)

    inventory_page.add_first_item_to_cart()
    time.sleep(2)
    inventory_page.open_cart()
    time.sleep(2)
