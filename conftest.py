import pytest
from utils.driver_factory import create_driver

BASE_URL = "https://www.saucedemo.com/"

@pytest.fixture(scope="function")
def driver():
    driver = create_driver(headless=False)
    driver.get(BASE_URL)
    yield driver
    driver.quit()
