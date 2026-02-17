from selenium.webdriver.common.by import By

class CartPage:

    CART_ITEMS = (By.CLASS_NAME, "cart_item")

    def __init__(self, driver):
        self.driver = driver

    def get_cart_items_count(self):
        return len(self.driver.find_elements(*self.CART_ITEMS))
