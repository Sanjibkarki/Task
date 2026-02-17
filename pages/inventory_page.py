from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
class InventoryPage:

    INVENTORY_LIST = (By.CLASS_NAME, "inventory_list")
    ADD_TO_CART_BUTTONS = (By.CLASS_NAME, "btn_inventory")
    ADD_TO_REMOVE_BUTTONS = (By.CLASS_NAME, "cart_button")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver

    def wait_for_page(self):
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(
                (By.CLASS_NAME, "inventory_list")
            )
        )


    def add_first_item_to_cart(self):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)
        buttons[0].click()

    def open_cart(self):
        self.driver.find_element(*self.CART_ICON).click()
        element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "cart_list"))    
        )
        buttons = self.driver.find_elements(*self.ADD_TO_REMOVE_BUTTONS)
        print(f"Buttons found: {len(buttons)}")
        time.sleep(2)
        for button in buttons:
            button.click()


